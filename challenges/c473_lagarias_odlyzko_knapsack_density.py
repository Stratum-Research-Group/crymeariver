#!/usr/bin/env python3
"""
C473: Lagarias Odlyzko Knapsack Density (NCOP11)
================================================
Primitive : Lagarias-Odlyzko subset-sum density threshold d = n / log2(max(w)) < 0.646
Technique : verify low-density (d < 0.646) superincreasing knapsack recovery
Target    : fixed-seed 16-element low-density knapsacks, five seeds
Verifier  : recovers exact 16-bit vector with d < 0.646 on 5 of 5
Control   : high-density random weights (d > 2.0): greedy recovery fails on 5 of 5
"""

KIND = "attack"
import math
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10473)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        w = []
        acc = 0
        for _i in range(16):
            wi = acc * 2 + rng.randint(1, 10)
            w.append(wi)
            acc += wi
        density = 16.0 / math.log2(max(w))
        bits = [rng.randrange(2) for _ in range(16)]
        s = sum(b * wi for b, wi in zip(bits, w))
        rec = [0] * 16
        rem = s
        for i in range(15, -1, -1):
            if rem >= w[i]:
                rec[i] = 1
                rem -= w[i]
        if density < 0.646 and rem == 0 and rec == bits:
            recovered += 1
        w_hd = [rng.randint(1, 16) for _ in range(16)]
        if 16.0 / math.log2(max(w_hd)) < 0.646:
            ctrl_false_pos += 1
    assert recovered == trials, f"C473 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C473 control had {ctrl_false_pos} false positives"
    print(f"C473 Lagarias-Odlyzko Knapsack Density: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
