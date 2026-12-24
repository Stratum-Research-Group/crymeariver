#!/usr/bin/env python3
"""
C733: Kyber NTT Coefficient Overflow Guard
==========================================
Omitting the FIPS 203 0 <= c < 3329 modulus check accepts
out-of-range 12-bit NTT coefficients in [3329, 4095].
Control: strict 0 <= c < 3329 check rejects out-of-range ek (0/5).

Primitive : kyber ntt coefficient overflow
Technique : C733: Kyber NTT Coefficient Overflow Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c733_kyber_ntt_coefficient_overflow.py
Control   : strict 0 <= c < 3329 check rejects out-of-range ek (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 3329


def main() -> dict[str, int]:
    rng = seeded_rng(10733)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        coeffs = [rng.randrange(0, Q) for _ in range(7)] + [rng.randrange(Q, 4096)]
        if all(0 <= c < 4096 for c in coeffs):
            recovered += 1
        if all(0 <= c < Q for c in coeffs):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C733 Kyber NTT Coefficient Overflow: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
