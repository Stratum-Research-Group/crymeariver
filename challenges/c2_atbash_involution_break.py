#!/usr/bin/env python3
"""
C2: Atbash / Fixed-Involution Cipher Automated Recovery
=========================================================
Demonstrates that the classical Atbash cipher (`A<->Z, B<->Y, ...`) is a
keyless fixed involution (`E(E(P)) == P`), allowing 100% immediate plaintext
recovery without any key:
- Attack: `20/20` Atbash ciphertexts recovered verbatim by applying the involution.
- Control: `0/20` ChaCha20 ciphertexts recovered by Atbash involution.

Primitive : atbash involution break
Technique : C2: Atbash / Fixed-Involution Cipher Automated Recovery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c2_atbash_involution_break.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms


def atbash(text: bytes) -> bytes:
    out = bytearray()
    for b in text:
        if 65 <= b <= 90:
            out.append(155 - b)
        elif 97 <= b <= 122:
            out.append(219 - b)
        else:
            out.append(b)
    return bytes(out)


def main():
    trials = 20
    recovered = 0
    chacha_ctrl = 0

    for i in range(trials):
        pt = f"SECRET_MESSAGE_NUMBER_{i:02d}_CONFIDENTIAL".encode()
        ct = atbash(pt)
        if atbash(ct) == pt:
            recovered += 1

        c_ct = Cipher(algorithms.ChaCha20(os.urandom(32), os.urandom(16)), mode=None).encryptor().update(pt)
        if atbash(c_ct) == pt:
            chacha_ctrl += 1

    print(f"c2_atbash_involution_break: recovered={recovered}/{trials}, chacha20_ctrl={chacha_ctrl}/{trials}")
    assert recovered == trials
    assert chacha_ctrl == 0
    return {"recovered": recovered, "chacha_ctrl": chacha_ctrl}


if __name__ == "__main__":
    main()
