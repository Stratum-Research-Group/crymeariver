#!/usr/bin/env python3
"""
C3: ROT13 Self-Inverse Substitution Automated Recovery
========================================================
Demonstrates that ROT13 (Caesar shift 13 over A-Z/a-z) is a keyless
self-inverse obfuscation (`ROT13(ROT13(P)) == P`), offering zero security:
- Attack: `20/20` ROT13 ciphertexts recovered verbatim without any key.
- Control: `0/20` ChaCha20 ciphertexts recovered by ROT13.

Primitive : rot13 self inverse break
Technique : C3: ROT13 Self-Inverse Substitution Automated Recovery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c3_rot13_self_inverse_break.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import codecs
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms


def main():
    trials = 20
    recovered = 0
    chacha_ctrl = 0

    for i in range(trials):
        pt = f"CONFIDENTIAL_RECORD_{i:02d}_ACCESS_GRANTED"
        ct = codecs.encode(pt, "rot_13")
        if codecs.encode(ct, "rot_13") == pt:
            recovered += 1

        c_raw = Cipher(algorithms.ChaCha20(os.urandom(32), os.urandom(16)), mode=None).encryptor().update(pt.encode())
        if codecs.encode(c_raw.decode("latin1"), "rot_13") == pt:
            chacha_ctrl += 1

    print(f"c3_rot13_self_inverse_break: recovered={recovered}/{trials}, chacha20_ctrl={chacha_ctrl}/{trials}")
    assert recovered == trials
    assert chacha_ctrl == 0
    return {"recovered": recovered, "chacha_ctrl": chacha_ctrl}


if __name__ == "__main__":
    main()
