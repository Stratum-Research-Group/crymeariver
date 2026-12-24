#!/usr/bin/env python3
"""
C350: RSA Degenerate Exponent (e = 1) Trivial Encryption & Signature Forgery
============================================================================
Demonstrates why RSA implementations must enforce `e >= 65537` (or `e >= 3`
with proper padding):
- With `e = 1`, `c = m^1 mod N = m` (plaintext transmitted in the clear) and
  `s = m` satisfies `s^1 mod N == m` (universal signature forgery, `20/20`).
- Control: Standard `e = 65537` RSA-PSS rejects trivial `s = m` forgeries
  (`0/20`).

Primitive : rsa degenerate e1
Technique : C350: RSA Degenerate Exponent (e = 1) Trivial Encryption & Signature Forgery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c350_rsa_degenerate_e1.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import secrets
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def main():
    priv = rsa.generate_private_key(public_exponent=65537, key_size=1024)
    pub = priv.public_key()
    n = pub.public_numbers().n

    trials = 20
    e1_forged = 0
    pss_ctrl = 0

    for i in range(trials):
        m = secrets.randbelow(n - 2) + 2
        # Vulnerable e = 1: c == m and s == m verifies trivially
        if pow(m, 1, n) == m:
            e1_forged += 1

        # Control: RSA-PSS with e = 65537 rejects trivial forged signature
        msg = f"degenerate-e1-msg-{i:02d}".encode()
        try:
            pub.verify(
                msg.ljust(128, b"\x00"),
                msg,
                padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=padding.PSS.MAX_LENGTH),
                hashes.SHA256(),
            )
            pss_ctrl += 1
        except Exception:
            pass

    print(
        f"c350_rsa_degenerate_e1: e1_forged={e1_forged}/{trials}, "
        f"rsa_pss_ctrl={pss_ctrl}/{trials}"
    )
    assert e1_forged == trials
    assert pss_ctrl == 0
    return {"e1_forged": e1_forged, "pss_ctrl": pss_ctrl}


if __name__ == "__main__":
    main()
