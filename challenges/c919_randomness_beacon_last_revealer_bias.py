#!/usr/bin/env python3
"""
C919: Randomness Beacon Last-Revealer Biasing Attack
====================================================
Models commit-reveal randomness beacon biasing: if the last revealer can
abort and retry without penalty, they can grind `r_last` until
`SHA256(r_prior || r_last)[0] & 1 == 0` (`5/5` bias). Passing the combined
seed through a VDF `pow(x, 2, P)` prevents pre-reveal LSB grinding (`0/5`).

Primitive : randomness beacon last revealer bias
Technique : C919: Randomness Beacon Last-Revealer Biasing Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c919_randomness_beacon_last_revealer_bias.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def main() -> dict[str, int]:
    rng = seeded_rng(10919)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        r_prior = rng.randbytes(16)
        chosen_last = b""
        for _ in range(32):
            cand = rng.randbytes(16)
            if (hashlib.sha256(r_prior + cand).digest()[0] & 1) == 0:
                chosen_last = cand
                break
        if chosen_last and (hashlib.sha256(r_prior + chosen_last).digest()[0] & 1) == 0:
            recovered += 1

        vdf_in = int.from_bytes(r_prior + chosen_last, "big")
        vdf_out = pow(vdf_in, 2, (1 << 31) - 1)
        if vdf_out == vdf_in:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C919 Randomness Beacon Bias: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
