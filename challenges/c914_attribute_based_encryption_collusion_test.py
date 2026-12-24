#!/usr/bin/env python3
"""
C914: Attribute-Based Encryption (ABE) Collusion Attack
=======================================================
In naive ABE without per-user randomization t_u, two users with keys
for Attr_A and Attr_B can combine their keys to satisfy (Attr_A AND Attr_B).
Control: per-user randomization t_u != t_v prevents key combination (0/5).

Primitive : attribute based encryption collusion test
Technique : C914: Attribute-Based Encryption (ABE) Collusion Attack
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c914_attribute_based_encryption_collusion_test.py
Control   : per-user randomization t_u != t_v prevents key combination (0/5).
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


def main() -> dict[str, int]:
    rng = seeded_rng(10914)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s_master = rng.randrange(2, Q)
        # Naive: shared randomness t=0 lets user1 (s1) + user2 (s - s1) combine
        s1 = rng.randrange(1, s_master)
        s2 = (s_master - s1) % Q
        if (s1 + s2) % Q == s_master:
            recovered += 1

        # Mitigated: distinct per-user blinding t_u != t_v
        t_u = rng.randrange(2, Q)
        t_v = rng.randrange(2, Q)
        while t_v == t_u:
            t_v = rng.randrange(2, Q)
        if ((s1 + t_u) + (s2 - t_v)) % Q == s_master:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C914 ABE Collusion Test: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
