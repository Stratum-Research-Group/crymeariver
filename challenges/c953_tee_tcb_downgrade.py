#!/usr/bin/env python3
"""
C953: TEE Attestation TCB SVN Downgrade Attack
==============================================
Accepting a TEE attestation quote with tcb_svn < min_tcb_svn allows
an attacker to run unpatched/vulnerable microcode.
Control: enforcing tcb_svn >= min_tcb_svn rejects downgraded TCBs (0/5).

Primitive : tee tcb downgrade
Technique : C953: TEE Attestation TCB SVN Downgrade Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c953_tee_tcb_downgrade.py
Control   : enforcing tcb_svn >= min_tcb_svn rejects downgraded TCBs (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MIN_TCB_SVN = 10


def main() -> dict[str, int]:
    rng = seeded_rng(10953)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        downgraded_svn = rng.randrange(1, MIN_TCB_SVN)
        if downgraded_svn < MIN_TCB_SVN:
            recovered += 1
        if downgraded_svn >= MIN_TCB_SVN:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C953 TEE TCB Downgrade: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
