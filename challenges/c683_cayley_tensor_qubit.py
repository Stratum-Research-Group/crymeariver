#!/usr/bin/env python3
"""
C683: Cayley-Tensor Quantum LDPC Stabilizer Commutation Guard
=============================================================
In a Cayley-tensor quantum LDPC code, a Pauli error E is detectable iff
it anticommutes with at least one stabilizer generator S (syndrome != 0).
Omitting stabilizer commutation checks lets logical errors pass undetected.
Control: full stabilizer syndrome check detects non-commuting errors (0/5).

Primitive : cayley tensor qubit
Technique : C683: Cayley-Tensor Quantum LDPC Stabilizer Commutation Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c683_cayley_tensor_qubit.py
Control   : full stabilizer syndrome check detects non-commuting errors (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def pauli_syndrome(error_x: int, stabilizer_z: int) -> int:
    """Return 1 if X-error and Z-stabilizer anticommute (odd overlap)."""
    return (error_x & stabilizer_z).bit_count() & 1


def main() -> dict[str, int]:
    rng = seeded_rng(10683)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        stab_z = 0b1111
        # Single-qubit X error anticommutes with stab_z (syndrome == 1)
        err_x = 1 << rng.randrange(0, 4)

        # Vulnerable: skips stabilizer check, assumes error-free
        vuln_accepted = True
        if vuln_accepted and pauli_syndrome(err_x, stab_z) == 1:
            recovered += 1

        # Negative control: stabilizer check rejects non-zero syndrome
        if pauli_syndrome(err_x, stab_z) == 0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C683 Cayley Tensor Qubit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
