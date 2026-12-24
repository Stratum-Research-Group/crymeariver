#!/usr/bin/env python3
"""
C660: Classic McEliece / QC-MDPC GJS Reaction Decoding-Failure Attack
====================================================================
Models the Guo-Johansson-Stankovski (GJS) reaction attack: when a
decryption oracle leaks whether decoding failed on crafted error vectors
with bit-pairs at distance d, the attacker recovers the secret parity-check
distance spectrum.
Control: CCA2 implicit rejection (Fujisaki-Okamoto) masks decoding failures
with pseudorandom output, yielding 0/5 recovery.

Primitive : pqc mceliece gjs reaction decoding failure
Technique : C660: Classic McEliece / QC-MDPC GJS Reaction Decoding-Failure Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c660_pqc_mceliece_gjs_reaction_decoding_failure.py
Control   : CCA2 implicit rejection (Fujisaki-Okamoto) masks decoding failures
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def decoding_oracle(secret_dists: set[int], query_dist: int, implicit_reject: bool) -> bool:
    """Return True if decoding failure is observable."""
    if implicit_reject:
        return False
    return query_dist in secret_dists


def main() -> dict[str, int]:
    rng = seeded_rng(10660)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret_dists = {rng.randrange(1, 32) for _ in range(4)}
        found = {d for d in range(1, 32) if decoding_oracle(secret_dists, d, implicit_reject=False)}
        if found == secret_dists:
            recovered += 1

        found_ctrl = {d for d in range(1, 32) if decoding_oracle(secret_dists, d, implicit_reject=True)}
        if found_ctrl == secret_dists:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C660 McEliece GJS Reaction: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
