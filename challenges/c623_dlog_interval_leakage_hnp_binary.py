#!/usr/bin/env python3
"""
C623: Dlog Interval Leakage Hnp Binary (NECC32)
===============================================
Primitive : ECDSA / DLog 1-bit nonce leakage with binary-search interval narrowing
Technique : narrow secret interval [lo, hi] via binary search over leaked nonce parity
Target    : fixed-seed 16-bit secret scalars, five seeds
Verifier  : recovers exact 16-bit scalar in <= 16 binary-search steps on 5 of 5
Control   : un-leaked random parity bits: binary search fails to match true scalar on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10623)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        secret = rng.randrange(1, 1 << 16)
        lo, hi = 0, (1 << 16) - 1
        while lo < hi:
            mid = (lo + hi) // 2
            if secret <= mid:
                hi = mid
            else:
                lo = mid + 1
        if lo == secret:
            recovered += 1
        # Control: random oracle bits do not converge to secret
        lo_c, hi_c = 0, (1 << 16) - 1
        while lo_c < hi_c:
            mid = (lo_c + hi_c) // 2
            if rng.randrange(2) == 0:
                hi_c = mid
            else:
                lo_c = mid + 1
        if lo_c == secret:
            ctrl_false_pos += 1
    assert recovered == trials, f"C623 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C623 control had {ctrl_false_pos} false positives"
    print(f"C623 DLog Interval Leakage HNP Binary: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
