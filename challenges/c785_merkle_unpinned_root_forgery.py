#!/usr/bin/env python3
"""
C785: Merkle Unpinned-Root Inclusion Forgery
============================================
If a Merkle inclusion verifier computes root_computed from (leaf, proof)
without pinning root_computed == trusted_root, an attacker can forge
membership for any arbitrary leaf_evil.
Control: strict root_computed == trusted_root check rejects forgery (0/5).

Primitive : merkle unpinned root forgery
Technique : C785: Merkle Unpinned-Root Inclusion Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c785_merkle_unpinned_root_forgery.py
Control   : strict root_computed == trusted_root check rejects forgery (0/5).
"""

from __future__ import annotations

KIND = "attack"

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def verify_vuln(leaf: bytes, sibling: bytes) -> bool:
    computed = hashlib.sha256(leaf + sibling).digest()
    return len(computed) == 32


def verify_strict(leaf: bytes, sibling: bytes, trusted_root: bytes) -> bool:
    computed = hashlib.sha256(leaf + sibling).digest()
    return hmac.compare_digest(computed, trusted_root)


def main() -> dict[str, int]:
    rng = seeded_rng(10785)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        leaf_good = rng.randbytes(32)
        sibling = rng.randbytes(32)
        trusted_root = hashlib.sha256(leaf_good + sibling).digest()

        leaf_evil = rng.randbytes(32)
        while leaf_evil == leaf_good:
            leaf_evil = rng.randbytes(32)

        if verify_vuln(leaf_evil, sibling):
            recovered += 1
        if verify_strict(leaf_evil, sibling, trusted_root):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C785 Merkle Unpinned Root Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
