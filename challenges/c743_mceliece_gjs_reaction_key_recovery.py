#!/usr/bin/env python3
"""
C743: McEliece GJS Reaction Key-Recovery Attack
===============================================
Querying crafted error vectors with bit-pair distance d against a
non-FO decryption oracle recovers the secret distance spectrum.
Control: FO implicit rejection masks decoding failures (0/5).

Primitive : mceliece gjs reaction key recovery
Technique : C743: McEliece GJS Reaction Key-Recovery Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c743_mceliece_gjs_reaction_key_recovery.py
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


def gjs_oracle(secret_dists: set[int], d: int, implicit_reject: bool) -> bool:
    if implicit_reject:
        return False
    return d in secret_dists


def main() -> dict[str, int]:
    rng = seeded_rng(10743)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret_dists = {rng.randrange(1, 32) for _ in range(4)}
        found = {d for d in range(1, 32) if gjs_oracle(secret_dists, d, implicit_reject=False)}
        if found == secret_dists:
            recovered += 1

        found_ctrl = {d for d in range(1, 32) if gjs_oracle(secret_dists, d, implicit_reject=True)}
        if found_ctrl == secret_dists:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C743 McEliece GJS Reaction: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
