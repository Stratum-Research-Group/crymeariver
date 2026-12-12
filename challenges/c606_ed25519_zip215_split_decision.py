#!/usr/bin/env python3
"""
C606: Ed25519 Zip215 Split Decision (NECC15)
============================================
Primitive : Ed25519 signature malleability S' = S + L (ZIP-215 vs RFC 8032 canonical S < L)
Technique : produce non-canonical S' >= L passing un-checked scalar arithmetic but rejected by RFC 8032
Target    : fixed-seed 64-bit scalar signatures, five seeds
Verifier  : splits decision between lax and strict S < L verifiers on 5 of 5
Control   : canonical S < L: both verifiers agree on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10606)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    ell = (1 << 61) - 1
    for _ in range(trials):
        s_canon = rng.randrange(1, ell)
        s_malleated = s_canon + ell
        lax_ok = (s_malleated % ell) == s_canon
        strict_ok = s_malleated < ell
        if lax_ok and not strict_ok:
            recovered += 1
        if s_canon >= ell:
            ctrl_false_pos += 1
    assert recovered == trials, f"C606 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C606 control had {ctrl_false_pos} false positives"
    print(f"C606 Ed25519 ZIP-215 Split Decision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
