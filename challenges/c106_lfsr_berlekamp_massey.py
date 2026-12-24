#!/usr/bin/env python3
"""
C106: LFSR Stream Cipher Break via Berlekamp-Massey Algorithm
=============================================================
Given `2*L = 64` consecutive output bits of a 32-bit Linear Feedback Shift
Register (LFSR), the Berlekamp-Massey algorithm recovers the exact minimal
GF(2) feedback polynomial and predicts the next 64 bits with 100% accuracy:
- Attack: `20/20` 32-bit LFSR streams cracked and next 64 bits predicted.
- Control: ChaCha20 keystream bits cannot be predicted by Berlekamp-Massey
  (`0/20` cracked).

Primitive : lfsr berlekamp massey
Technique : C106: LFSR Stream Cipher Break via Berlekamp-Massey Algorithm
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c106_lfsr_berlekamp_massey.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import os
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms


def lfsr32_stream(seed: int, taps: int, n_bits: int) -> list[int]:
    state = seed & 0xFFFFFFFF
    out = []
    for _ in range(n_bits):
        out.append(state & 1)
        fb = (state & taps).bit_count() & 1
        state = (state >> 1) | (fb << 31)
    return out


def berlekamp_massey(bits: list[int]) -> tuple[list[int], int]:
    n = len(bits)
    c = [1] + [0] * n
    b = [1] + [0] * n
    L, m = 0, -1
    for i in range(n):
        d = bits[i]
        for j in range(1, L + 1):
            d ^= c[j] & bits[i - j]
        if d:
            t = c[:]
            shift = i - m
            for j in range(n - shift):
                c[j + shift] ^= b[j]
            if 2 * L <= i:
                L = i + 1 - L
                m = i
                b = t
    return c[: L + 1], L


def predict_from_bm(poly: list[int], L: int, history: list[int], count: int) -> list[int]:
    seq = history[:]
    for _ in range(count):
        nxt = 0
        for j in range(1, L + 1):
            nxt ^= poly[j] & seq[-j]
        seq.append(nxt)
    return seq[len(history) :]


def main():
    trials = 20
    lfsr_cracked = 0
    chacha_ctrl = 0
    taps = 0x80200003  # primitive 32-bit LFSR polynomial

    for _ in range(trials):
        seed = secrets.randbits(32) or 1
        stream = lfsr32_stream(seed, taps, 128)
        poly, L = berlekamp_massey(stream[:64])
        if predict_from_bm(poly, L, stream[:64], 64) == stream[64:]:
            lfsr_cracked += 1

        # Control: ChaCha20 keystream
        ks = Cipher(algorithms.ChaCha20(os.urandom(32), os.urandom(16)), mode=None).encryptor().update(b"\x00" * 16)
        c_bits = [(ks[i // 8] >> (i % 8)) & 1 for i in range(128)]
        c_poly, c_L = berlekamp_massey(c_bits[:64])
        if predict_from_bm(c_poly, c_L, c_bits[:64], 64) == c_bits[64:]:
            chacha_ctrl += 1

    print(
        f"c106_lfsr_berlekamp_massey: lfsr32_cracked={lfsr_cracked}/{trials}, "
        f"chacha20_ctrl={chacha_ctrl}/{trials}"
    )
    assert lfsr_cracked == trials
    assert chacha_ctrl == 0
    return {"lfsr_cracked": lfsr_cracked, "chacha_ctrl": chacha_ctrl}


if __name__ == "__main__":
    main()
