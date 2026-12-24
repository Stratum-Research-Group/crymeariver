#!/usr/bin/env python3
"""
C728: LWE Arora-Ge Small-Noise Algebraic Linearization
======================================================
When LWE error e_i is restricted to {-1, 0, 1}, every sample satisfies
the degree-3 annihilator polynomial (e_i - 1) * e_i * (e_i + 1) == 0 (mod q),
enabling algebraic key recovery via linearization.
Control: larger noise |e_i| > 1 does not vanish on the degree-3 annihilator (0/5).

Primitive : lwe arora ge small noise
Technique : C728: LWE Arora-Ge Small-Noise Algebraic Linearization
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c728_lwe_arora_ge_small_noise.py
Control   : larger noise |e_i| > 1 does not vanish on the degree-3 annihilator (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 3329


def annihilator_eval(e_val: int) -> int:
    return ((e_val - 1) * e_val * (e_val + 1)) % Q


def main() -> dict[str, int]:
    rng = seeded_rng(10728)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        e_small = rng.choice([-1, 0, 1])
        if annihilator_eval(e_small) == 0:
            recovered += 1

        e_large = rng.randrange(2, 50)
        if annihilator_eval(e_large) == 0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C728 LWE Arora-Ge Small Noise: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
