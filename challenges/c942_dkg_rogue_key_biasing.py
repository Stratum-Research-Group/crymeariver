#!/usr/bin/env python3
"""
C942: DKG Adaptive Rogue-Key Selection Biasing Attack
=====================================================
Models a 2-party DKG without commit-before-reveal: if Party 2 waits to see
Party 1's public share `Y1 = g^{s1}` and then chooses `Y2 = g^x * Y1^{-1}`,
the aggregate key `Y = Y1 * Y2 = g^x` is controlled by Party 2 alone.
Enforcing a cryptographic commitment `H(Y_i || r_i)` before revealing `Y_i`
prevents adaptive rogue-key cancellation.

Primitive : dkg rogue key biasing
Technique : C942: DKG Adaptive Rogue-Key Selection Biasing Attack
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c942_dkg_rogue_key_biasing.py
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
SCALE = "toy"
Q = 1000000289
P = 2 * Q + 1
G = 4


def main() -> dict[str, int]:
    rng = seeded_rng(10942)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s1 = rng.randrange(2, Q - 1)
        y1 = pow(G, s1, P)
        x_rogue = rng.randrange(2, Q - 1)
        y2_rogue = (pow(G, x_rogue, P) * pow(y1, -1, P)) % P

        if (y1 * y2_rogue) % P == pow(G, x_rogue, P):
            recovered += 1

        # Commit-before-reveal: Party 2 committed to y2_orig before seeing y1
        y2_orig = pow(G, rng.randrange(2, Q - 1), P)
        r2 = rng.randbytes(16)
        commit2 = hashlib.sha256(f"{y2_orig}:".encode() + r2).digest()
        if hashlib.sha256(f"{y2_rogue}:".encode() + r2).digest() == commit2:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C942 DKG Rogue-Key Biasing: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
