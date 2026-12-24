#!/usr/bin/env python3
"""
C59: TEA (Tiny Encryption Algorithm) Equivalent-Key Collision
==============================================================
TEA's 128-bit key `(k0, k1, k2, k3)` has 3 equivalent keys for every key:
flipping bit 31 of both `k0` and `k1` (or both `k2` and `k3`) cancels out
inside `((v1 << 4) + k0) ^ (v1 + sum) ^ ((v1 >> 5) + k1)` in every single
round, producing byte-for-byte identical ciphertexts for all plaintexts:
- Attack: `20/20` TEA equivalent-key pairs produce identical ciphertexts.
- Control: `0/20` AES-128 keys with flipped MSBs produce identical ciphertexts.

Primitive : tea equivalent keys property
Technique : C59: TEA (Tiny Encryption Algorithm) Equivalent-Key Collision
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c59_tea_equivalent_keys_property.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
import random
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

MASK32 = 0xFFFFFFFF
DELTA = 0x9E3779B9


def tea_encrypt(v0: int, v1: int, key: tuple[int, int, int, int]) -> tuple[int, int]:
    k0, k1, k2, k3 = key
    s = 0
    for _ in range(32):
        s = (s + DELTA) & MASK32
        v0 = (v0 + ((((v1 << 4) + k0) ^ (v1 + s) ^ ((v1 >> 5) + k1)))) & MASK32
        v1 = (v1 + ((((v0 << 4) + k2) ^ (v0 + s) ^ ((v0 >> 5) + k3)))) & MASK32
    return v0, v1


def main():
    rng = random.Random(2026)
    trials = 20
    collided = 0
    aes_ctrl = 0

    for _ in range(trials):
        v0, v1 = rng.getrandbits(32), rng.getrandbits(32)
        k0, k1, k2, k3 = (rng.getrandbits(32) for _ in range(4))
        k_equiv = (k0 ^ 0x80000000, k1 ^ 0x80000000, k2, k3)

        if tea_encrypt(v0, v1, (k0, k1, k2, k3)) == tea_encrypt(v0, v1, k_equiv):
            collided += 1

        # Control: AES-128 has no MSB-flip equivalent keys
        ak = os.urandom(16)
        ak_flip = bytes([ak[0] ^ 0x80]) + ak[1:]
        pt = os.urandom(16)
        c1 = Cipher(algorithms.AES(ak), modes.ECB()).encryptor().update(pt)
        c2 = Cipher(algorithms.AES(ak_flip), modes.ECB()).encryptor().update(pt)
        if c1 == c2:
            aes_ctrl += 1

    print(f"c59_tea_equivalent_keys_property: collided={collided}/{trials}, aes128_ctrl={aes_ctrl}/{trials}")
    assert collided == trials
    assert aes_ctrl == 0
    return {"collided": collided, "aes_ctrl": aes_ctrl}


if __name__ == "__main__":
    main()
