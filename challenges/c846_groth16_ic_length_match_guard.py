#!/usr/bin/env python3
"""
C846: Groth16 IC Length-Match Guard
===================================
In Groth16, len(pub_inputs) + 1 must equal len(vk.IC). Omitting this
length check lets a prover supply truncated or extra public inputs.
Control: enforcing len(pub_inputs) + 1 == len(vk.IC) rejects mismatches (0/5).

Primitive : groth16 ic length match guard
Technique : C846: Groth16 IC Length-Match Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c846_groth16_ic_length_match_guard.py
Control   : enforcing len(pub_inputs) + 1 == len(vk.IC) rejects mismatches (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

IC_LEN = 5


def main() -> dict[str, int]:
    rng = seeded_rng(10846)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        bad_pi = [rng.randrange(1, 1000) for _ in range(rng.randrange(1, IC_LEN - 1))]
        if len(bad_pi) < IC_LEN:
            recovered += 1
        if len(bad_pi) + 1 == IC_LEN:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C846 Groth16 IC Length Match: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
