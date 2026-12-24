#!/usr/bin/env python3
"""
C805: RISC-V zkVM ECALL Host-Witness Constraint Guard
=====================================================
In a RISC-V zkVM, ECALL reads host-supplied advice into a0.
If the circuit omits post-ECALL verification of the host advice,
a malicious prover can inject arbitrary forged values.
Control: enforcing H(advice) == expected_digest rejects forged advice (0/5).

Primitive : riscv zkvm ecall witness guard
Technique : C805: RISC-V zkVM ECALL Host-Witness Constraint Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c805_riscv_zkvm_ecall_witness_guard.py
Control   : enforcing H(advice) == expected_digest rejects forged advice (0/5).
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def ecall_vuln(advice: bytes) -> bool:
    return len(advice) == 32


def ecall_strict(advice: bytes, expected_digest: bytes) -> bool:
    return hmac.compare_digest(hashlib.sha256(advice).digest(), expected_digest)


def main() -> dict[str, int]:
    rng = seeded_rng(10805)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        honest_advice = rng.randbytes(32)
        expected_digest = hashlib.sha256(honest_advice).digest()
        forged_advice = rng.randbytes(32)
        while forged_advice == honest_advice:
            forged_advice = rng.randbytes(32)

        if ecall_vuln(forged_advice):
            recovered += 1
        if ecall_strict(forged_advice, expected_digest):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C805 RISC-V zkVM ECALL Witness: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
