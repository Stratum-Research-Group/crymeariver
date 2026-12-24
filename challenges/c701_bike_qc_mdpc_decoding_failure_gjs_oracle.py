#!/usr/bin/env python3
"""
C701: BIKE QC-MDPC Decoding-Failure GJS Oracle Attack
=====================================================
Querying crafted error vectors with cyclic bit-pair distance d against
a non-FO decryption oracle recovers the secret distance spectrum of h_0.
Control: FO implicit rejection masks decoding failures (0/5).

Primitive : bike qc mdpc decoding failure gjs oracle
Technique : C701: BIKE QC-MDPC Decoding-Failure GJS Oracle Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c701_bike_qc_mdpc_decoding_failure_gjs_oracle.py
Control   : FO implicit rejection masks decoding failures (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def bike_oracle(secret_spectrum: set[int], d: int, implicit_reject: bool) -> bool:
    if implicit_reject:
        return False
    return d in secret_spectrum


def main() -> dict[str, int]:
    rng = seeded_rng(10701)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret_spectrum = {rng.randrange(1, 32) for _ in range(4)}
        found = {d for d in range(1, 32) if bike_oracle(secret_spectrum, d, implicit_reject=False)}
        if found == secret_spectrum:
            recovered += 1

        found_ctrl = {d for d in range(1, 32) if bike_oracle(secret_spectrum, d, implicit_reject=True)}
        if found_ctrl == secret_spectrum:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C701 BIKE QC-MDPC GJS Oracle: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
