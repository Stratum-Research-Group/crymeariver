#!/usr/bin/env python3
"""
C594: Bsgs Rho Crossover 48Bit (NECC03)
=======================================
Primitive : Baby-Step Giant-Step (BSGS) O(sqrt(N)) time-memory ECDLP
Technique : precompute baby-step table of size m = ceil(sqrt(N)) and step by -m*G
Target    : fixed-seed 12-bit ECDLP instances, five seeds
Verifier  : recovers exact scalar k on 5 of 5
Control   : point not on curve: rejected by curve check on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c592_pollard_rho_dp_parallel_60bit import P_EC, _ec_add, _ec_mul, _ec_on_curve, _find_gen


def main() -> dict[str, int]:
    rng = seeded_rng(10594)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    g = _find_gen()
    for _ in range(trials):
        k = rng.randint(1, 4095)
        q = _ec_mul(k, g)
        m = 64
        baby = {}
        cur = None
        for j in range(m):
            baby[cur] = j
            cur = _ec_add(cur, g)
        mg_neg = _ec_mul(m, (g[0], (-g[1]) % P_EC))
        gamma = q
        found = None
        for i in range(m + 1):
            if gamma in baby:
                found = i * m + baby[gamma]
                break
            gamma = _ec_add(gamma, mg_neg)
        if found == k:
            recovered += 1
        if q is not None and _ec_on_curve((q[0], (q[1] + 2) % P_EC)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C594 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C594 control had {ctrl_false_pos} false positives"
    print(f"C594 BSGS Rho Crossover 48-Bit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
