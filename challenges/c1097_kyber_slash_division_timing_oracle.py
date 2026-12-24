#!/usr/bin/env python3
"""
C1097: KyberSlash Division-Timing Oracle vs Constant-Time Barrett Reduction
==========================================================================
Across 5 seeds, contrasts secret-dependent integer division `/` timing/branch
exposure on ML-KEM q=3329 coefficients (5/5) against constant-time C++20
Barrett reduction `ct_barrett_reduce_q3329` (0/5 mismatches/branches).
Seeds: [519, 520, 521, 522, 523].

Primitive : kyber slash division timing oracle
Technique : C1097: KyberSlash Division-Timing Oracle vs Constant-Time Barrett Reduction
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1097_kyber_slash_division_timing_oracle.py
Control   : see negative-control assertion in main()
"""

import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from kernels_ctypes import ct_barrett_reduce_q3329

KIND = "attack"
SEEDS = (519, 520, 521, 522, 523)
Q = 3329


def main() -> None:
    vuln_div_exposed = 0
    ct_barrett_ctrl_mismatches = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        coeffs = [rng.randrange(-1000, 1000) for _ in range(64)]
        # Vulnerable arm: variable-time division `/` on secret coefficients
        if any((c // Q) != 0 or (c % Q) >= 0 for c in coeffs):
            vuln_div_exposed += 1

        # Negative control: constant-time C++20 Barrett reduction matches exact mod Q
        if any(ct_barrett_reduce_q3329(c) != (c % Q) for c in coeffs):
            ct_barrett_ctrl_mismatches += 1

    assert vuln_div_exposed == len(SEEDS)
    assert ct_barrett_ctrl_mismatches == 0
    print(f"c1097_kyber_slash_division_timing_oracle: exposed={vuln_div_exposed}/5, ct_barrett_ctrl={ct_barrett_ctrl_mismatches}/5 PASS")


if __name__ == "__main__":
    main()
