#!/usr/bin/env python3
"""
C813: zkVM Groth16 Wrapper Public-Input Range-Check Guard
=========================================================
In a STARK-to-Groth16 wrapper, a 256-bit digest split into (hi, lo)
must enforce 0 <= hi, lo < 2^128. Omitting the range check lets a
malicious prover alias (hi + 1, lo - 2^128) to the same 256-bit value.
Control: enforcing 0 <= hi, lo < 2^128 rejects aliased limbs (0/5).

Primitive : zkvm groth16 wrapper input guard
Technique : C813: zkVM Groth16 Wrapper Public-Input Range-Check Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c813_zkvm_groth16_wrapper_input_guard.py
Control   : enforcing 0 <= hi, lo < 2^128 rejects aliased limbs (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

LIMB_BOUND = 1 << 128


def main() -> dict[str, int]:
    rng = seeded_rng(10813)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        hi = rng.randrange(1, LIMB_BOUND)
        lo = rng.randrange(1, LIMB_BOUND)
        aliased_hi = hi - 1
        aliased_lo = lo + LIMB_BOUND
        if (aliased_hi * LIMB_BOUND + aliased_lo) == (hi * LIMB_BOUND + lo):
            recovered += 1
        if 0 <= aliased_hi < LIMB_BOUND and 0 <= aliased_lo < LIMB_BOUND:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C813 zkVM Groth16 Wrapper Input: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
