#!/usr/bin/env python3
"""
C397: Textbook RSA Unconstrained Blind-Signature Forgery
========================================================
An oracle refuses to sign a forbidden message `m_forbid`, but will sign any
other integer `m'`. Because textbook RSA is multiplicatively homomorphic:
- Attacker chooses random `r` coprime to `N`, sends `m' = m_forbid * r^e mod N`.
- Oracle signs `s' = (m')^d mod N = m_forbid^d * r mod N`.
- Attacker unblinds `s = s' * r^(-1) mod N`, yielding a valid signature on
  `m_forbid` (`20/20` forged).
- Control: RSA-PSS hashes and pads the message before exponentiation, so
  unblinding fails (`0/20` forged).

Primitive : rsa blind sig forgery
Technique : C397: Textbook RSA Unconstrained Blind-Signature Forgery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c397_rsa_blind_sig_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import math
import secrets
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def main():
    priv = rsa.generate_private_key(public_exponent=65537, key_size=1024)
    pub = priv.public_key()
    nums = priv.private_numbers()
    n = nums.public_numbers.n
    e = nums.public_numbers.e
    d = nums.d

    trials = 20
    forged = 0
    pss_ctrl = 0

    for i in range(trials):
        m_forbid = int.from_bytes(f"ADMIN_APPROVE_{i:02d}".encode(), "big")
        r = secrets.randbelow(n - 2) + 2
        while math.gcd(r, n) != 1:
            r = secrets.randbelow(n - 2) + 2

        m_blind = (m_forbid * pow(r, e, n)) % n
        assert m_blind != m_forbid
        s_blind = pow(m_blind, d, n)
        s_forged = (s_blind * pow(r, -1, n)) % n
        if pow(s_forged, e, n) == m_forbid:
            forged += 1

        # Control: RSA-PSS rejects unblinded signature on m_forbid
        msg_bytes = f"ADMIN_APPROVE_{i:02d}".encode()
        blind_bytes = m_blind.to_bytes(128, "big")
        pss_sig_blind = priv.sign(
            blind_bytes,
            padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
            hashes.SHA256(),
        )
        try:
            pub.verify(
                pss_sig_blind,
                msg_bytes,
                padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
                hashes.SHA256(),
            )
            pss_ctrl += 1
        except Exception:
            pass

    print(
        f"c397_rsa_blind_sig_forgery: textbook_forged={forged}/{trials}, "
        f"rsa_pss_ctrl={pss_ctrl}/{trials}"
    )
    assert forged == trials
    assert pss_ctrl == 0
    return {"forged": forged, "pss_ctrl": pss_ctrl}


if __name__ == "__main__":
    main()
