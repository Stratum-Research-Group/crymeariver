#!/usr/bin/env python3
"""
C880: Garbled Circuits Free-XOR Delta LSB == 0 Leak
===================================================
In Free-XOR with point-and-permute, Delta must have LSB(Delta) == 1
so that W_0 and W_1 = W_0 ^ Delta have opposite color bits.
If LSB(Delta) == 0, both labels share the same color bit.
Control: enforcing Delta |= 1 guarantees opposite color bits (0/5).

Primitive : garbled circuits free xor delta lsb
Technique : C880: Garbled Circuits Free-XOR Delta LSB == 0 Leak
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c880_garbled_circuits_free_xor_delta_lsb.py
Control   : enforcing Delta |= 1 guarantees opposite color bits (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    seeds = (10880, 10939)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            w0 = rng.getrandbits(128)
            delta_even = rng.getrandbits(128) & ~1
            w1_bad = w0 ^ delta_even
            if (w0 & 1) == (w1_bad & 1):
                recovered += 1

            delta_odd = delta_even | 1
            w1_good = w0 ^ delta_odd
            if (w0 & 1) == (w1_good & 1):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C880 Garbled Circuits Free-XOR LSB: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
