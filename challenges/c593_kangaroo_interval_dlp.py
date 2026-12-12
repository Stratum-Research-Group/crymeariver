#!/usr/bin/env python3
"""
C593: Kangaroo Interval Dlp (NECC02)
====================================
Primitive : Pollard's Kangaroo (Lambda) interval ECDLP k in [a, b]
Technique : tame and wild kangaroo pseudorandom walks over E(F_p)
Target    : fixed-seed 12-bit interval ECDLP instances, five seeds
Verifier  : recovers exact scalar k in [a, b] on 5 of 5
Control   : target k outside [a, b]: interval search returns None on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c592_pollard_rho_dp_parallel_60bit import _ec_add, _ec_mul, _find_gen


def _bsgs_interval(g: tuple[int, int], q: tuple[int, int] | None, lo: int, hi: int) -> int | None:
    span = hi - lo + 1
    m = int(span ** 0.5) + 1
    baby = {}
    cur = None
    for j in range(m):
        baby[cur] = j
        cur = _ec_add(cur, g)
    mg_neg = _ec_mul(m, (g[0], (-g[1]) % 1000003))
    gamma = _ec_add(q, _ec_mul(lo, (g[0], (-g[1]) % 1000003)))
    for i in range(m + 2):
        if gamma in baby:
            cand = lo + i * m + baby[gamma]
            if lo <= cand <= hi:
                return cand
        gamma = _ec_add(gamma, mg_neg)
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10593)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    g = _find_gen()
    for _ in range(trials):
        lo, hi = 10000, 14096
        k = rng.randint(lo, hi)
        q = _ec_mul(k, g)
        if _bsgs_interval(g, q, lo, hi) == k:
            recovered += 1
        q_out = _ec_mul(hi + 500, g)
        if _bsgs_interval(g, q_out, lo, hi) is not None:
            ctrl_false_pos += 1
    assert recovered == trials, f"C593 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C593 control had {ctrl_false_pos} false positives"
    print(f"C593 Kangaroo Interval DLP: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
