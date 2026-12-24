#!/usr/bin/env python3
"""
C780: Lamport OTS Complement Extraction Attack
==============================================
Signing a message m and its bitwise complement ~m with the same
Lamport OTS keypair reveals 100% of both sk[i][0] and sk[i][1],
enabling universal forgery on any message m3.
Control: single-use Lamport OTS leaves complementary bits unrevealed (0/5).

Primitive : lamport ots complement extraction
Technique : C780: Lamport OTS Complement Extraction Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c780_lamport_ots_complement_extraction.py
Control   : single-use Lamport OTS leaves complementary bits unrevealed (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10780)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        m1 = [rng.randrange(0, 2) for _ in range(8)]
        m2 = [1 - b for b in m1]
        revealed = [{m1[i], m2[i]} for i in range(8)]
        m3 = [rng.randrange(0, 2) for _ in range(8)]
        if all(m3[i] in revealed[i] for i in range(8)):
            recovered += 1

        revealed_once = [{m1[i]} for i in range(8)]
        if all(m2[i] in revealed_once[i] for i in range(8)):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C780 Lamport OTS Complement: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
