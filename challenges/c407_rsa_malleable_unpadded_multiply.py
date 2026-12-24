#!/usr/bin/env python3
"""
C407: Unpadded RSA Chosen-Ciphertext Multiplicative Blinding Attack
===================================================================
Against a decryption oracle that refuses to decrypt target ciphertext `c`
directly, textbook RSA's multiplicative homomorphism lets an attacker submit
`c' = c * 2^e mod N`, receive `m' = 2*m mod N`, and recover `m = m' * 2^(-1) mod N`:
- Attack: `20/20` secret plaintexts recovered via multiplicative CCA blinding.
- Control: `0/20` RSA-OAEP ciphertexts survive blinding (ValueError rejected).

Primitive : rsa malleable unpadded multiply
Technique : C407: Unpadded RSA Chosen-Ciphertext Multiplicative Blinding Attack
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c407_rsa_malleable_unpadded_multiply.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding, rsa


def main():
    trials = 20
    recovered = 0
    oaep_ctrl = 0

    priv = rsa.generate_private_key(public_exponent=65537, key_size=1024)
    pub = priv.public_key()
    n = pub.public_numbers().n
    e = 65537
    d = priv.private_numbers().d

    for _ in range(trials):
        msg = os.urandom(32)
        m = int.from_bytes(msg, "big")
        c = pow(m, e, n)

        # Vulnerable textbook RSA oracle (refuses c, decrypts any c' != c)
        c_blind = (c * pow(2, e, n)) % n
        assert c_blind != c
        m_blind = pow(c_blind, d, n)
        m_rec = (m_blind * pow(2, -1, n)) % n
        if m_rec == m:
            recovered += 1

        # Control: RSA-OAEP rejects blinded ciphertext
        oaep_ct = pub.encrypt(
            msg,
            padding.OAEP(
                mgf=padding.MGF1(algorithm=hashes.SHA256()),
                algorithm=hashes.SHA256(),
                label=None,
            ),
        )
        oaep_blind = ((int.from_bytes(oaep_ct, "big") * pow(2, e, n)) % n).to_bytes(128, "big")
        try:
            priv.decrypt(
                oaep_blind,
                padding.OAEP(
                    mgf=padding.MGF1(algorithm=hashes.SHA256()),
                    algorithm=hashes.SHA256(),
                    label=None,
                ),
            )
            oaep_ctrl += 1
        except ValueError:
            pass

    print(f"c407_rsa_malleable_unpadded_multiply: recovered={recovered}/{trials}, oaep_ctrl={oaep_ctrl}/{trials}")
    assert recovered == trials
    assert oaep_ctrl == 0
    return {"recovered": recovered, "oaep_ctrl": oaep_ctrl}


if __name__ == "__main__":
    main()
