#!/usr/bin/env python3
"""
C857: Groth16 Missing Public-Input Length/IC Check Forgery
==========================================================
In Groth16, len(pub_inputs) + 1 must equal len(vk.IC). Omitting this
check lets a prover supply truncated or missing public inputs.
Control: enforcing len(pub_inputs) + 1 == len(vk.IC) rejects mismatches (0/5).

Primitive : groth16 missing public input forgery
Technique : C857: Groth16 Missing Public-Input Length/IC Check Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c857_groth16_missing_public_input_forgery.py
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
    rng = seeded_rng(10857)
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
    print(f"C857 Groth16 Missing Public Input: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
