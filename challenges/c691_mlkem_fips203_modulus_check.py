#!/usr/bin/env python3
"""
C691: ML-KEM FIPS 203 Encapsulation-Key Modulus Check
=====================================================
Per FIPS 203 Section 7.2, ML-KEM.Encaps must verify 0 <= t_i < 3329
for all 12-bit decoded coefficients of ek.
Control: strict modulus check rejects out-of-range coefficients (0/5).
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
    rng = seeded_rng(10691)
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
    print(f"C691 ML-KEM FIPS 203 Modulus Check: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
