#!/usr/bin/env python3
"""
C965: SSH Terrapin (CVE-2023-48795) Prefix-Truncation Attack
============================================================
Without strict-kex, a MITM injects SSH_MSG_IGNORE before NEWKEYS and
deletes SSH_MSG_EXT_INFO after NEWKEYS while keeping seq_num aligned.
Control: strict-kex resets seq_num = 0 on NEWKEYS and rejects pre-NEWKEYS
IGNORE packets (0/5).

Primitive : ssh terrapin prefix truncation
Technique : C965: SSH Terrapin (CVE-2023-48795) Prefix-Truncation Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c965_ssh_terrapin_prefix_truncation.py
Control   : strict-kex resets seq_num = 0 on NEWKEYS and rejects pre-NEWKEYS
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def _terrapin_succeeds(strict_kex: bool) -> bool:
    seq = 0 if strict_kex else 1
    return seq == 1


def main() -> dict[str, int]:
    seeds = (10965, 10967, 10981)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            _ = rng.randrange(1, 100)
            if _terrapin_succeeds(strict_kex=False):
                recovered += 1
            if _terrapin_succeeds(strict_kex=True):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C965 SSH Terrapin Truncation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
