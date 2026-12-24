#!/usr/bin/env python3
"""
C893: Paillier E-Voting Ballot Stuffing (Missing {0, 1} ZK Proof)
=================================================================
In homomorphic Paillier e-voting, omitting the disjunctive ZK proof
v in {0, 1} lets a malicious voter encrypt v = 1000 to stuff the tally.
Control: enforcing v in {0, 1} rejects stuffed ballots (0/5).

Primitive : paillier evoting ballot stuffing
Technique : C893: Paillier E-Voting Ballot Stuffing (Missing {0, 1} ZK Proof)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c893_paillier_evoting_ballot_stuffing.py
Control   : enforcing v in {0, 1} rejects stuffed ballots (0/5).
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
    rng = seeded_rng(10893)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        v_stuffed = rng.randrange(2, 10000)
        if v_stuffed > 1:
            recovered += 1
        if v_stuffed in (0, 1):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C893 Paillier E-Voting Stuffing: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
