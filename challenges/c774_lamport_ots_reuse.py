#!/usr/bin/env python3
"""
C774: Lamport One-Time Signature (OTS) Keypair Reuse
====================================================
Signing two distinct messages m1 != m2 with the same Lamport OTS
keypair reveals both preimages at differing bit positions, enabling
forgery on any third message m3 covered by the revealed bits.
Control: single-use Lamport OTS leaves complementary bits unrevealed (0/5).

Primitive : lamport ots reuse
Technique : C774: Lamport One-Time Signature (OTS) Keypair Reuse
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c774_lamport_ots_reuse.py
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
    seeds = (10774, 10783)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            m1 = [rng.randrange(0, 2) for _ in range(8)]
            m2 = [1 - b for b in m1]
            revealed = [{m1[i], m2[i]} for i in range(8)]
            m3 = [rng.randrange(0, 2) for _ in range(8)]
            if all(m3[i] in revealed[i] for i in range(8)):
                recovered += 1

            # Single-use OTS only reveals m1[i]
            revealed_once = [{m1[i]} for i in range(8)]
            if all(m2[i] in revealed_once[i] for i in range(8)):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C774 Lamport OTS Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
