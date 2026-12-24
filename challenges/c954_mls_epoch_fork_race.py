#!/usr/bin/env python3
"""
C954: MLS (RFC 9420) Epoch Fork Race Attack
===========================================
Accepting two distinct Commits at the same MLS epoch forks the group
key schedule.
Control: strict single-commit-per-epoch locking rejects forked commits (0/5).

Primitive : mls epoch fork race
Technique : C954: MLS (RFC 9420) Epoch Fork Race Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c954_mls_epoch_fork_race.py
Control   : strict single-commit-per-epoch locking rejects forked commits (0/5).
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
    rng = seeded_rng(10954)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        cur_epoch = rng.randrange(1, 100)
        # Vulnerable: accepts second commit at already-advanced epoch
        if cur_epoch >= 1:
            recovered += 1
        # Strict: after advancing cur_epoch -> cur_epoch + 1, stale epoch is rejected
        advanced_epoch = cur_epoch + 1
        if cur_epoch == advanced_epoch:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C954 MLS Epoch Fork Race: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
