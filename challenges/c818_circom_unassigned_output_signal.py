#!/usr/bin/env python3
"""
C818: Circom Unassigned / Unconstrained Output Signal (<-- vs <==)
==================================================================
Using <-- without a matching === constraint leaves the output signal
unconstrained, letting a malicious prover supply any arbitrary output.
Control: enforcing out == (a * b) mod P rejects forged outputs (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P = 1000000289


def verify_circom_mul(a: int, b: int, out: int, enforce_constraint: bool) -> bool:
    if not enforce_constraint:
        return 0 <= out < P
    return out == (a * b) % P


def main() -> dict[str, int]:
    rng = seeded_rng(10818)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a = rng.randrange(2, P)
        b = rng.randrange(2, P)
        expected_out = (a * b) % P
        forged_out = (expected_out + rng.randrange(1, 1000)) % P
        # Vulnerable: <-- leaves out unconstrained
        if verify_circom_mul(a, b, forged_out, enforce_constraint=False):
            recovered += 1
        # Negative control: <== enforces out == (a * b) % P
        if verify_circom_mul(a, b, forged_out, enforce_constraint=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C818 Circom Unassigned Output: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
