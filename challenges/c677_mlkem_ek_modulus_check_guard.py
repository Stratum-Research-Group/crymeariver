#!/usr/bin/env python3
"""
C677: ML-KEM (FIPS 203) Encapsulation-Key Modulus Check Guard
=============================================================
Per FIPS 203 Section 7.2, ML-KEM.Encaps must verify that every 12-bit
decoded coefficient t_i of ek satisfies 0 <= t_i < q = 3329.
Omitting this check allows out-of-range coefficients (3329 <= t_i < 4096).
Control: strict FIPS 203 modulus check rejects out-of-range ek (0/5).

Primitive : mlkem ek modulus check guard
Technique : C677: ML-KEM (FIPS 203) Encapsulation-Key Modulus Check Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c677_mlkem_ek_modulus_check_guard.py
Control   : strict FIPS 203 modulus check rejects out-of-range ek (0/5).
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


def encaps_vuln(coeffs: list[int]) -> bool:
    """Vulnerable: skips 0 <= c < 3329 check."""
    return all(0 <= c < 4096 for c in coeffs)


def encaps_strict(coeffs: list[int]) -> bool:
    """Mitigated: enforces FIPS 203 modulus check 0 <= c < 3329."""
    return all(0 <= c < Q for c in coeffs)


def main() -> dict[str, int]:
    rng = seeded_rng(10677)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        malformed_ek = [rng.randrange(0, Q) for _ in range(7)] + [rng.randrange(Q, 4096)]
        if encaps_vuln(malformed_ek):
            recovered += 1
        if encaps_strict(malformed_ek):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C677 ML-KEM ek Modulus Check: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
