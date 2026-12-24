#!/usr/bin/env python3
"""
C917: Commit-Reveal Front-Running Missing Salt
==============================================
Committing to a small-domain choice via H(choice) without a random salt
lets an attacker brute-force choice in O(|domain|).
Control: committing H(choice || 256-bit salt) blocks brute-force (0/5).

Primitive : commit reveal front running missing salt
Technique : C917: Commit-Reveal Front-Running Missing Salt
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c917_commit_reveal_front_running_missing_salt.py
Control   : committing H(choice || 256-bit salt) blocks brute-force (0/5).
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10917)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        choice = rng.randrange(0, 4)
        comm_unsalted = hashlib.sha256(bytes([choice])).digest()
        guessed = next(c for c in range(4) if hmac.compare_digest(hashlib.sha256(bytes([c])).digest(), comm_unsalted))
        if guessed == choice:
            recovered += 1

        salt = rng.randbytes(32)
        comm_salted = hashlib.sha256(bytes([choice]) + salt).digest()
        if any(hmac.compare_digest(hashlib.sha256(bytes([c])).digest(), comm_salted) for c in range(4)):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C917 Commit-Reveal Missing Salt: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
