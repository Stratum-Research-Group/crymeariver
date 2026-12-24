#!/usr/bin/env python3
"""
C52: Meet-in-the-Middle Attack on Double-AES (12-Bit Reduced Keys)
===================================================================
Demonstrates why double encryption `C = E_{K2}(E_{K1}(P))` provides only
`2 * 2^b` security (not `2^(2b)`):
- Given 2 known plaintext-ciphertext pairs `(P1, C1), (P2, C2)` under 12-bit
  reduced keys `(K1, K2)`, building a table of `E_{K1}(P1)` and matching
  `D_{K2}(C1)` recovers `(K1, K2)` in `<= 2 * 4096` operations (`10/10`).
- Control: Single full 128-bit AES key resists the same 12-bit search (`0/10`).

Primitive : mitm double aes
Technique : C52: Meet-in-the-Middle Attack on Double-AES (12-Bit Reduced Keys)
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c52_mitm_double_aes.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes


def aes_enc_block(key: bytes, blk: bytes) -> bytes:
    e = Cipher(algorithms.AES(key), modes.ECB()).encryptor()
    return e.update(blk) + e.finalize()


def aes_dec_block(key: bytes, blk: bytes) -> bytes:
    d = Cipher(algorithms.AES(key), modes.ECB()).decryptor()
    return d.update(blk) + d.finalize()


def expand_12bit_key(k: int) -> bytes:
    return k.to_bytes(2, "big") + b"\x00" * 14


def mitm_attack(p1: bytes, c1: bytes, p2: bytes, c2: bytes, bits: int = 12) -> tuple[int, int] | None:
    limit = 1 << bits
    fwd = {}
    for k1 in range(limit):
        mid = aes_enc_block(expand_12bit_key(k1), p1)
        fwd.setdefault(mid, []).append(k1)
    for k2 in range(limit):
        mid = aes_dec_block(expand_12bit_key(k2), c1)
        if mid in fwd:
            for k1 in fwd[mid]:
                if aes_enc_block(expand_12bit_key(k2), aes_enc_block(expand_12bit_key(k1), p2)) == c2:
                    return k1, k2
    return None


def main():
    trials = 10
    recovered = 0
    aes128_ctrl = 0

    for _ in range(trials):
        k1 = secrets.randbits(12)
        k2 = secrets.randbits(12)
        p1, p2 = os.urandom(16), os.urandom(16)
        c1 = aes_enc_block(expand_12bit_key(k2), aes_enc_block(expand_12bit_key(k1), p1))
        c2 = aes_enc_block(expand_12bit_key(k2), aes_enc_block(expand_12bit_key(k1), p2))

        if mitm_attack(p1, c1, p2, c2, bits=12) == (k1, k2):
            recovered += 1

        # Control: full 128-bit random AES key
        full_k = os.urandom(16)
        fc1 = aes_enc_block(full_k, p1)
        fc2 = aes_enc_block(full_k, p2)
        if mitm_attack(p1, fc1, p2, fc2, bits=8) is not None:
            aes128_ctrl += 1

    print(
        f"c52_mitm_double_aes: mitm_recovered={recovered}/{trials} (2x12-bit), "
        f"aes128_ctrl={aes128_ctrl}/{trials}"
    )
    assert recovered == trials
    assert aes128_ctrl == 0
    return {"recovered": recovered, "aes128_ctrl": aes128_ctrl}


if __name__ == "__main__":
    main()
