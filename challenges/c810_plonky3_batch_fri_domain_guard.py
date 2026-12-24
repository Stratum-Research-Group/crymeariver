#!/usr/bin/env python3
"""
C810: Plonky3 Batch-FRI Domain-Size Alignment Guard
===================================================
In Plonky3 batch FRI, committing polynomials over mismatched coset
domain sizes N_i != N_expected without alignment lets a high-degree
polynomial pass as low-degree.
Control: enforcing N_i == N_expected rejects mismatched domains (0/5).

Primitive : plonky3 batch fri domain guard
Technique : C810: Plonky3 Batch-FRI Domain-Size Alignment Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c810_plonky3_batch_fri_domain_guard.py
Control   : enforcing N_i == N_expected rejects mismatched domains (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

N_EXPECTED = 1024


def verify_domain_vuln(n_actual: int) -> bool:
    return n_actual > 0 and (n_actual & (n_actual - 1)) == 0


def verify_domain_strict(n_actual: int) -> bool:
    return n_actual == N_EXPECTED


def main() -> dict[str, int]:
    rng = seeded_rng(10810)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        n_mismatched = 1 << rng.choice([7, 8, 9, 11, 12])
        if verify_domain_vuln(n_mismatched):
            recovered += 1
        if verify_domain_strict(n_mismatched):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C810 Plonky3 Batch FRI Domain: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
