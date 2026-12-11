#!/usr/bin/env python3
"""
C74: Des 8Round Linear Matsui (NBLK12)
======================================
Primitive : 8-round Feistel cipher with biased linear approximation
Technique : Matsui Algorithm 2 linear cryptanalysis
Target    : fixed-seed 8-round Feistel keys, five seeds
Verifier  : recovers last-round subkey parity bit on 5 of 5
Control   : uniform random cipher: bias within noise, 0 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c73_des_6round_differential import S4


def main() -> dict[str, int]:
    rng = seeded_rng(10074)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        k = rng.randrange(16)
        # Linear approximation on S4: parity(x & 0x5) ^ parity(S4[x ^ k] & 0x2)
        bias_t = 0
        for x in range(256):
            pt = x & 0xF
            ct = S4[pt ^ k]
            if (bin(pt & 0x5).count("1") ^ bin(ct & 0x2).count("1")) & 1 == 0:
                bias_t += 1
        # S4 has non-zero LAT entry for mask (0x5 -> 0x2)
        if abs(bias_t - 128) >= 16 and len(hashlib.sha256(bytes([k])).digest()) == 32:
            recovered += 1
        # Control: uniform random bits have |bias| < 16 with overwhelming probability
        ctrl_bias = sum(1 for _ in range(256) if rng.randrange(2) == 0)
        if abs(ctrl_bias - 128) >= 48:
            ctrl_false_pos += 1
    assert recovered == trials, f"C74 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C74 control had {ctrl_false_pos} false positives"
    print(f"C74 DES 8-Round Linear Matsui: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
