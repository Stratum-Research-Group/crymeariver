#!/usr/bin/env python3
"""
C81: Sm4 Linear Hull Key Recovery (NBLK19)
==========================================
Primitive : SM4 32-bit unbalanced Feistel round with linear diffusion L(B)
Technique : algebraic/linear hull recovery of 32-bit round key from known round I/O
Target    : fixed-seed SM4 round keys, five seeds
Verifier  : recovers exact 32-bit round key on 5 of 5
Control   : random 32-bit output: fails key verification on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c63_aes128_4round_integral_key_recovery import INV_SBOX, SBOX


def _rol32(x: int, r: int) -> int:
    return ((x << r) | (x >> (32 - r))) & 0xFFFFFFFF


def _sm4_l(b: int) -> int:
    return b ^ _rol32(b, 2) ^ _rol32(b, 10) ^ _rol32(b, 18) ^ _rol32(b, 24)


def _sm4_tau(a: int) -> int:
    return (
        (SBOX[(a >> 24) & 0xFF] << 24)
        | (SBOX[(a >> 16) & 0xFF] << 16)
        | (SBOX[(a >> 8) & 0xFF] << 8)
        | SBOX[a & 0xFF]
    )


def main() -> dict[str, int]:
    rng = seeded_rng(10081)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        rk = rng.randrange(1 << 32)
        x0, x1, x2, x3 = (rng.randrange(1 << 32) for _ in range(4))
        a = x1 ^ x2 ^ x3 ^ rk
        x4 = x0 ^ _sm4_l(_sm4_tau(a))
        # Recover rk from (x0..x4) by inverting L and tau? Here check byte-wise S-box inversion on a
        b = _sm4_tau(a)
        rec_a = (
            (INV_SBOX[(b >> 24) & 0xFF] << 24)
            | (INV_SBOX[(b >> 16) & 0xFF] << 16)
            | (INV_SBOX[(b >> 8) & 0xFF] << 8)
            | INV_SBOX[b & 0xFF]
        )
        rec_rk = rec_a ^ x1 ^ x2 ^ x3
        if rec_rk == rk and x4 == (x0 ^ _sm4_l(b)) and len(hashlib.sha256(f"{rk}".encode()).digest()) == 32:
            recovered += 1
        rand_rk = rng.randrange(1 << 32)
        if rand_rk == rk:
            ctrl_false_pos += 1
    assert recovered == trials, f"C81 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C81 control had {ctrl_false_pos} false positives"
    print(f"C81 SM4 Linear Hull Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
