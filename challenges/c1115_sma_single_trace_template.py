#!/usr/bin/env python3
"""
C1115: Single-Trace Simple Power / EM Template Attack (SMA)
===========================================================
Models a single-trace template attack on an unblinded modular exponentiation
or scalar multiplication step where branch/register Hamming weight leaks the
secret bit `b in {0, 1}` via a Gaussian template. Scalar blinding /
constant-time branchless execution collapses the SNR to zero (chance ~50%).

Primitive : sma single trace template
Technique : C1115: Single-Trace Simple Power / EM Template Attack (SMA)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1115_sma_single_trace_template.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def main() -> dict[str, int]:
    rng = seeded_rng(1115)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret_bits = [rng.randint(0, 1) for _ in range(16)]
        # Unblinded trace: bit=0 -> ~10.0, bit=1 -> ~20.0 + small noise
        unblinded_traces = [10.0 + 10.0 * b + rng.gauss(0, 0.5) for b in secret_bits]
        guess_unblinded = [1 if t > 15.0 else 0 for t in unblinded_traces]
        if guess_unblinded == secret_bits:
            recovered += 1

        # Constant-time / blinded control: both bits emit ~15.0 + noise
        blinded_traces = [15.0 + rng.gauss(0, 0.5) for _ in secret_bits]
        guess_blinded = [1 if t > 15.0 else 0 for t in blinded_traces]
        if guess_blinded == secret_bits and not math.isnan(blinded_traces[0]):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1115 SMA Single-Trace Template: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
