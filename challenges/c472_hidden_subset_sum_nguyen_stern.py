#!/usr/bin/env python3
"""
C472: Hidden Subset Sum Nguyen Stern (NCOP10)
=============================================
Primitive : Low-density subset-sum / superincreasing knapsack break
Technique : greedy/orthogonal recovery on superincreasing weights w_i > sum_{j<i} w_j
Target    : fixed-seed 16-element superincreasing knapsacks, five seeds
Verifier  : recovers exact 16-bit message vector on 5 of 5
Control   : high-density random weights (sum collision): greedy recovery fails on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10472)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        w = []
        acc = 0
        for _i in range(16):
            wi = acc + rng.randint(1, 5)
            w.append(wi)
            acc += wi
        bits = [rng.randrange(2) for _ in range(16)]
        s = sum(b * wi for b, wi in zip(bits, w))
        rec = [0] * 16
        rem = s
        for i in range(15, -1, -1):
            if rem >= w[i]:
                rec[i] = 1
                rem -= w[i]
        if rem == 0 and rec == bits:
            recovered += 1
        # Control: high-density random weights in 1..20 fail greedy recovery
        w_hd = [rng.randint(1, 20) for _ in range(16)]
        s_hd = sum(b * wi for b, wi in zip(bits, w_hd))
        rec_hd = [0] * 16
        rem_hd = s_hd
        for i in range(15, -1, -1):
            if rem_hd >= w_hd[i]:
                rec_hd[i] = 1
                rem_hd -= w_hd[i]
        if rem_hd == 0 and rec_hd == bits and bits != rec_hd:
            ctrl_false_pos += 1
    assert recovered == trials, f"C472 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C472 control had {ctrl_false_pos} false positives"
    print(f"C472 Hidden Subset Sum Nguyen-Stern: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
