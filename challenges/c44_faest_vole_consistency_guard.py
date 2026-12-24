#!/usr/bin/env python3
"""
C44 [MODEL]: FAEST MPC-in-the-Head AES-VOLE Consistency Check Verifier.
Verifies VOLE correlation consistency v + u * delta == w over GF(2^128) and
cryptography AES-128 witness block evaluation.

Primitive : faest vole consistency guard
Technique : C44 [MODEL]: FAEST MPC-in-the-Head AES-VOLE Consistency Check Verifier.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c44_faest_vole_consistency_guard.py
Control   : see negative-control assertion in main()
"""

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

KIND = "model"
SCALE = "library"
GF128_MOD = (1 << 128) | 0x87  # x^128 + x^7 + x^2 + x + 1


def gf128_mul(a: int, b: int) -> int:
    res = 0
    for _ in range(128):
        if b & 1:
            res ^= a
        b >>= 1
        a <<= 1
        if a & (1 << 128):
            a ^= GF128_MOD
    return res


def verify_vole_correlation(u: int, v: int, w: int, delta: int) -> bool:
    return (v ^ gf128_mul(u, delta)) == w


def main() -> None:
    key = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
    pt = bytes.fromhex("00112233445566778899aabbccddeeff")
    enc = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    ct = enc.update(pt) + enc.finalize()
    assert ct == bytes.fromhex("69c4e0d86a7b0430d8cdb78070b4c55a")

    u = int.from_bytes(key, "big")
    delta = 0x9E3779B97F4A7C15F39CC0605CEDC834
    v = 0x123456789ABCDEF0FEDCBA9876543210
    w = v ^ gf128_mul(u, delta)
    assert verify_vole_correlation(u, v, w, delta)
    assert not verify_vole_correlation(u ^ 1, v, w, delta)
    print("C44 FAEST AES-VOLE Consistency Verifier (FIPS 197 + GF(2^128) VOLE): PASS")


if __name__ == "__main__":
    main()
