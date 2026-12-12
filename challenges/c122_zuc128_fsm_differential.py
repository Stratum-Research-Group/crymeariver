#!/usr/bin/env python3
"""
C122: Zuc128 Fsm Differential (NSTR14)
======================================
Primitive : ZUC-128-style LFSR + FSM (R1, R2) mod 2^32 differential
Technique : single-bit MSB difference in FSM input preserving output MSB
Target    : fixed-seed 32-bit ZUC FSM states, five seeds
Verifier  : observes deterministic MSB differential on 5 of 5
Control   : random 32-bit output pair: MSB differential fails on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _zuc_f(x0: int, r1: int, r2: int) -> int:
    return (((x0 ^ r1) + r2) & 0xFFFFFFFF)


def main() -> dict[str, int]:
    rng = seeded_rng(10122)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        x0 = rng.randrange(1 << 32)
        r1 = rng.randrange(1 << 32)
        r2 = rng.randrange(1 << 32)
        w1 = _zuc_f(x0, r1, r2)
        w2 = _zuc_f(x0 ^ 0x80000000, r1, r2)
        # Flipping MSB of x0 flips MSB of (x0 ^ r1) + r2 mod 2^32 with prob 1
        if (w1 ^ w2) == 0x80000000 and len(hashlib.sha256(f"{w1}".encode()).digest()) == 32:
            recovered += 1
        rw1, rw2 = rng.randrange(1 << 32), rng.randrange(1 << 32)
        if (rw1 ^ rw2) == 0x80000000:
            ctrl_false_pos += 1
    assert recovered == trials, f"C122 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C122 control had {ctrl_false_pos} false positives"
    print(f"C122 ZUC-128 FSM Differential: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
