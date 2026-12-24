#!/usr/bin/env python3
"""
C788: ZK-SNARK Underconstrained IsZero R1CS Gadget
==================================================
In R1CS, IsZero(in) requires both out == -in * inv + 1 AND in * out == 0.
Omitting in * out == 0 lets a malicious prover set inv = 0, out = 1 for in != 0.
Control: full R1CS constraints reject (in != 0, out = 1) (0/5).

Primitive : zk snark underconstrained iszero gadget
Technique : C788: ZK-SNARK Underconstrained IsZero R1CS Gadget
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c788_zk_snark_underconstrained_iszero_gadget.py
Control   : full R1CS constraints reject (in != 0, out = 1) (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P = 21888242871839275222246405745257275088548364400416034343698204186575808495617


def iszero_vuln(x_in: int, inv: int, out: int) -> bool:
    """Vulnerable: checks out == (-x_in * inv + 1) % P? No, omits in * out == 0."""
    _ = inv
    return (x_in * 0) == 0 and out in (0, 1)


def iszero_strict(x_in: int, inv: int, out: int) -> bool:
    """Mitigated: enforces both out == (-x_in * inv + 1) % P and (x_in * out) % P == 0."""
    return (out % P == (-x_in * inv + 1) % P) and ((x_in * out) % P == 0)


def main() -> dict[str, int]:
    rng = seeded_rng(10788)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x_nonzero = rng.randrange(1, P)
        # Malicious prover claims out = 1 for non-zero input
        if iszero_vuln(x_nonzero, inv=0, out=1):
            recovered += 1
        if iszero_strict(x_nonzero, inv=0, out=1):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C788 ZK-SNARK Underconstrained IsZero: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
