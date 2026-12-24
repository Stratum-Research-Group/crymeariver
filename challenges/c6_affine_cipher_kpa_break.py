#!/usr/bin/env python3
"""
C6: Affine Cipher (C = a*P + b mod 256) Known-Plaintext Key Recovery
======================================================================
The byte-wise affine cipher `C = (a * P + b) mod 256` (with odd `a`) is
completely broken by 2 known plaintext-ciphertext bytes `(p0, c0)` and
`(p1, c1)` with odd `(p1 - p0)`:
  a = (c1 - c0) * (p1 - p0)^(-1) mod 256
  b = (c0 - a * p0) mod 256
- Attack: `20/20` random `(a, b)` keys recovered exactly.
- Control: AES-128-ECB is non-affine; fitting `(a, b)` fails to predict a 3rd
  block (`0/20`).

Primitive : affine cipher kpa break
Technique : C6: Affine Cipher (C = a*P + b mod 256) Known-Plaintext Key Recovery
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c6_affine_cipher_kpa_break.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def main():
    trials = 20
    affine_recovered = 0
    aes_ctrl = 0

    for _ in range(trials):
        a = (secrets.randbelow(128) * 2) | 1
        b = secrets.randbelow(256)
        p0, p1 = 0x10, 0x11  # diff = 1 (odd -> invertible mod 256)
        c0 = (a * p0 + b) & 0xFF
        c1 = (a * p1 + b) & 0xFF

        a_rec = ((c1 - c0) * pow((p1 - p0) & 0xFF, -1, 256)) & 0xFF
        b_rec = (c0 - a_rec * p0) & 0xFF
        if (a_rec, b_rec) == (a, b):
            affine_recovered += 1

        # Control: AES-128-ECB
        key = os.urandom(16)
        enc = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
        ac0 = enc.update(bytes([p0]) + b"\x00" * 15)[0]
        ac1 = enc.update(bytes([p1]) + b"\x00" * 15)[0]
        aa = (ac1 - ac0) & 0xFF
        ab = (ac0 - aa * p0) & 0xFF
        # Check prediction on 4 distinct bytes
        preds_ok = all(
            ((aa * p + ab) & 0xFF) == enc.update(bytes([p]) + b"\x00" * 15)[0]
            for p in (0x12, 0x13, 0x14, 0x15)
        )
        if preds_ok:
            aes_ctrl += 1

    print(
        f"c6_affine_cipher_kpa_break: affine_recovered={affine_recovered}/{trials}, "
        f"aes128_ctrl={aes_ctrl}/{trials}"
    )
    assert affine_recovered == trials
    assert aes_ctrl == 0
    return {"affine_recovered": affine_recovered, "aes_ctrl": aes_ctrl}


if __name__ == "__main__":
    main()
