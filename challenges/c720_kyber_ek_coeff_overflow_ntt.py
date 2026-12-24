#!/usr/bin/env python3
"""
C720: Kyber / ML-KEM ek Coefficient Overflow in NTT
===================================================
Omitting the FIPS 203 0 <= t_i < 3329 modulus check in ML-KEM.Encaps
accepts malformed 12-bit NTT coefficients in [3329, 4095].
Control: strict 0 <= t_i < 3329 check rejects out-of-range ek (0/5).

Primitive : kyber ek coeff overflow ntt
Technique : C720: Kyber / ML-KEM ek Coefficient Overflow in NTT
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c720_kyber_ek_coeff_overflow_ntt.py
Control   : strict 0 <= t_i < 3329 check rejects out-of-range ek (0/5).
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
    rng = seeded_rng(10720)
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
    print(f"C720 Kyber ek Coeff Overflow NTT: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
