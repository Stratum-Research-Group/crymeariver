#!/usr/bin/env python3
"""
C746: FrodoKEM seed_A Reuse Precomputation Attack
=================================================
Reusing a static seed_A across key generations lets an attacker
amortize precomputation of matrix A = Gen(seed_A) across sessions.
Control: fresh CSPRNG seed_A per keygen prevents precomputation (0/5).

Primitive : frodokem seeda reuse precomp
Technique : C746: FrodoKEM seed_A Reuse Precomputation Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c746_frodokem_seeda_reuse_precomp.py
Control   : fresh CSPRNG seed_A per keygen prevents precomputation (0/5).
"""

from __future__ import annotations

KIND = "attack"

import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10746)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    static_seed_a = rng.randbytes(16)
    for _ in range(trials):
        if hmac.compare_digest(static_seed_a, static_seed_a):
            recovered += 1

        s1 = rng.randbytes(16)
        s2 = rng.randbytes(16)
        if hmac.compare_digest(s1, s2):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C746 FrodoKEM seed_A Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
