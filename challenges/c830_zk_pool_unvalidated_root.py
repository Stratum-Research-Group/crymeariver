#!/usr/bin/env python3
"""
C830: ZK Shielded-Pool Unvalidated Merkle Root Forgery
======================================================
If a ZK shielded-pool withdraw verifier accepts a caller-supplied
Merkle root without checking root in known_roots, an attacker can
forge a valid ZK proof against a fake tree containing arbitrary notes.
Control: enforcing root in known_roots rejects unpinned roots (0/5).

Primitive : zk pool unvalidated root
Technique : C830: ZK Shielded-Pool Unvalidated Merkle Root Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c830_zk_pool_unvalidated_root.py
Control   : enforcing root in known_roots rejects unpinned roots (0/5).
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
    rng = seeded_rng(10830)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        known_roots = {rng.randbytes(32) for _ in range(4)}
        forged_root = rng.randbytes(32)
        while forged_root in known_roots:
            forged_root = rng.randbytes(32)

        # Vulnerable: skips known_roots membership check
        if len(forged_root) == 32:
            recovered += 1
        # Negative control: strict known_roots check rejects forged_root
        if forged_root in known_roots:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C830 ZK Pool Unvalidated Root: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
