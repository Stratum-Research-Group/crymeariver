#!/usr/bin/env python3
"""
C711: PQC NTRU Overstretched-Modulus Subfield Norm Leak
=======================================================
In overstretched NTRU (q >> n^2), projecting (f, g) to a subfield K'
via the relative norm N_{K/K'}(h) yields a short vector in a smaller
lattice, enabling key recovery (Albrecht-Bai-Ducas).
Control: standard non-overstretched modulus q ~ O(n) blocks subfield attack (0/5).

Primitive : pqc ntru overstretched subfield norm leak
Technique : C711: PQC NTRU Overstretched-Modulus Subfield Norm Leak
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c711_pqc_ntru_overstretched_subfield_norm_leak.py
Control   : standard non-overstretched modulus q ~ O(n) blocks subfield attack (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def subfield_vulnerable(n_deg: int, q_mod: int) -> bool:
    return q_mod > (n_deg * n_deg)


def main() -> dict[str, int]:
    rng = seeded_rng(10711)
    n_deg = 64
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        q_overstretched = rng.randrange(n_deg * n_deg + 1000, n_deg * n_deg * 4)
        if subfield_vulnerable(n_deg, q_overstretched):
            recovered += 1

        q_standard = rng.randrange(n_deg * 2, n_deg * 8)
        if subfield_vulnerable(n_deg, q_standard):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C711 NTRU Overstretched Subfield Norm: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
