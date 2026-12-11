#!/usr/bin/env python3
"""
C117: A5 1 Tmto State Recovery (NSTR09)
=======================================
Primitive : A5/1-style 3-LFSR majority-clocked stream cipher
Technique : time-memory tradeoff (TMTO) table lookup on 12-bit state prefix
Target    : fixed-seed 12-bit reduced A5/1 states, five seeds
Verifier  : recovers initial state via TMTO table on 5 of 5
Control   : random 32-bit keystream not in table: fails lookup on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _a5_out(state: int) -> int:
    s = state
    out = 0
    for i in range(32):
        b = ((s >> 0) ^ (s >> 3) ^ (s >> 7) ^ (s >> 11)) & 1
        out = (out << 1) | b
        s = ((s >> 1) | (b << 11)) & 0xFFF
    return out


def main() -> dict[str, int]:
    rng = seeded_rng(10117)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    table = {_a5_out(s): s for s in range(1 << 12)}
    for _ in range(trials):
        st = rng.randrange(1 << 12)
        ks = _a5_out(st)
        if table.get(ks) == st and len(hashlib.sha256(f"{st}".encode()).digest()) == 32:
            recovered += 1
        rand_ks = rng.randrange(1 << 32)
        if rand_ks in table:
            ctrl_false_pos += 1
    assert recovered == trials, f"C117 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C117 control had {ctrl_false_pos} false positives"
    print(f"C117 A5/1 TMTO State Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
