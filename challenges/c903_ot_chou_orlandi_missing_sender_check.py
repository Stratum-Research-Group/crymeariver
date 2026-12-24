#!/usr/bin/env python3
"""
C903: Chou-Orlandi OT Missing Receiver-Point Subgroup Check
===========================================================
In Chou-Orlandi OT over a safe-prime group P = 2*Q + 1, if the sender
skips checking B^Q == 1 (mod P), a malicious receiver can send B = -1
(order 2) to leak sk mod 2.
Control: enforcing B^Q == 1 (mod P) and B != 1 rejects torsion points (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1


def main() -> dict[str, int]:
    rng = seeded_rng(10903)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a_sender = rng.randrange(2, Q)
        b_torsion = P - 1
        leaked_lsb = 0 if pow(b_torsion, a_sender, P) == 1 else 1
        if leaked_lsb == (a_sender & 1):
            recovered += 1

        if pow(b_torsion, Q, P) == 1:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C903 Chou-Orlandi OT Check: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
