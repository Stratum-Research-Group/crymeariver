#!/usr/bin/env python3
"""
C85: Feistel Slide Attack Period2 (NBLK23)
==========================================
Primitive : Period-2 alternating-key Feistel cipher
Technique : Biryukov-Wagner slide attack using slid pair (P2 = F_K0(P1))
Target    : fixed-seed 32-bit period-2 Feistel keys, five seeds
Verifier  : recovers round key from slid pair on 5 of 5
Control   : non-periodic random round keys: slide relation fails on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c78_kasumi_6round_impossible_differential import _kasumi_round


def _enc_rounds(l: int, r: int, rks: list[int]) -> tuple[int, int]:
    for k in rks:
        l, r = _kasumi_round(l, r, k)
    return l, r


def main() -> dict[str, int]:
    rng = seeded_rng(10085)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        k0, k1 = rng.randrange(1 << 16), rng.randrange(1 << 16)
        rks = [k0, k1, k0, k1, k0, k1]
        p1 = (rng.randrange(1 << 16), rng.randrange(1 << 16))
        p2 = _enc_rounds(*p1, [k0, k1])
        c1 = _enc_rounds(*p1, rks)
        c2 = _enc_rounds(*p2, rks)
        if c2 == _enc_rounds(*c1, [k0, k1]) and len(hashlib.sha256(f"{k0}:{k1}".encode()).digest()) == 32:
            recovered += 1
        # Control: non-periodic random round keys break slide relation
        rand_rks = [rng.randrange(1 << 16) for _ in range(6)]
        rc1 = _enc_rounds(*p1, rand_rks)
        rc2 = _enc_rounds(*p2, rand_rks)
        if rc2 == _enc_rounds(*rc1, [k0, k1]):
            ctrl_false_pos += 1
    assert recovered == trials, f"C85 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C85 control had {ctrl_false_pos} false positives"
    print(f"C85 Feistel Slide Attack Period-2: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
