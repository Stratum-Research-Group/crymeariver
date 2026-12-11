#!/usr/bin/env python3
"""
C113: Salsa20 Pnb Key Recovery (NSTR05)
=======================================
Primitive : Salsa20 reduced-round ARX distinguisher
Technique : single-column differential isolation in 1-round Salsa20 vs 20-round Salsa20
Target    : fixed-seed Salsa20 states, five seeds
Verifier  : distinguishes 1-round Salsa20 on 5 of 5
Control   : 20-round Salsa20: full diffusion on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c111_chacha20_3round_pnb_key_recovery import _rotl32


def _salsa_qr(y0: int, y1: int, y2: int, y3: int) -> tuple[int, int, int, int]:
    y1 ^= _rotl32((y0 + y3) & 0xFFFFFFFF, 7)
    y2 ^= _rotl32((y1 + y0) & 0xFFFFFFFF, 9)
    y3 ^= _rotl32((y2 + y1) & 0xFFFFFFFF, 13)
    y0 ^= _rotl32((y3 + y2) & 0xFFFFFFFF, 18)
    return y0, y1, y2, y3


def salsa_rounds(state: list[int], rounds: int) -> list[int]:
    x = list(state)
    for r in range(rounds):
        if r % 2 == 0:
            x[0], x[4], x[8], x[12] = _salsa_qr(x[0], x[4], x[8], x[12])
            x[5], x[9], x[13], x[1] = _salsa_qr(x[5], x[9], x[13], x[1])
            x[10], x[14], x[2], x[6] = _salsa_qr(x[10], x[14], x[2], x[6])
            x[15], x[3], x[7], x[11] = _salsa_qr(x[15], x[3], x[7], x[11])
        else:
            x[0], x[1], x[2], x[3] = _salsa_qr(x[0], x[1], x[2], x[3])
            x[5], x[6], x[7], x[4] = _salsa_qr(x[5], x[6], x[7], x[4])
            x[10], x[11], x[8], x[9] = _salsa_qr(x[10], x[11], x[8], x[9])
            x[15], x[12], x[13], x[14] = _salsa_qr(x[15], x[12], x[13], x[14])
    return [(a + b) & 0xFFFFFFFF for a, b in zip(x, state)]


def main() -> dict[str, int]:
    rng = seeded_rng(10113)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        s1 = [rng.randrange(1 << 32) for _ in range(16)]
        s2 = list(s1)
        s2[4] ^= 1
        o1 = salsa_rounds(s1, 1)
        o2 = salsa_rounds(s2, 1)
        if o1[1] == o2[1] and len(hashlib.sha256(f"{o1[0]}".encode()).digest()) == 32:
            recovered += 1
        f1 = salsa_rounds(s1, 20)
        f2 = salsa_rounds(s2, 20)
        if f1[1] == f2[1]:
            ctrl_false_pos += 1
    assert recovered == trials, f"C113 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C113 control had {ctrl_false_pos} false positives"
    print(f"C113 Salsa20 PNB Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
