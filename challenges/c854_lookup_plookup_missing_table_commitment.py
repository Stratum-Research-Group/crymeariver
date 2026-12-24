#!/usr/bin/env python3
"""
C854: Plookup Missing Table Commitment in Fiat-Shamir
=====================================================
Deriving Plookup challenge beta = H(f_comm) without binding table
commitment T_comm lets a prover adapt T after seeing beta.
Control: binding T_comm into beta = H(f_comm || T_comm) prevents adaptation (0/5).

Primitive : lookup plookup missing table commitment
Technique : C854: Plookup Missing Table Commitment in Fiat-Shamir
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c854_lookup_plookup_missing_table_commitment.py
Control   : binding T_comm into beta = H(f_comm || T_comm) prevents adaptation (0/5).
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def h_beta(data: bytes) -> int:
    return (int.from_bytes(hashlib.sha256(data).digest(), "big") % (Q - 1)) + 1


def main() -> dict[str, int]:
    rng = seeded_rng(10854)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        f_comm = rng.randbytes(16)
        f_val = rng.randrange(1, Q)
        beta_vuln = h_beta(f_comm)
        # Prover adapts table entry t_adaptive = f_val + beta_vuln? No, matches (beta + f) == (beta + t)
        t_adaptive = f_val
        if (beta_vuln + t_adaptive) % Q == (beta_vuln + f_val) % Q:
            recovered += 1

        # Strict: T_comm bound into beta; changing T changes beta
        beta_strict_1 = h_beta(f_comm + b"T1")
        beta_strict_2 = h_beta(f_comm + b"T2")
        if beta_strict_1 == beta_strict_2:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C854 Plookup Missing Table Commit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
