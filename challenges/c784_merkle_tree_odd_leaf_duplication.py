#!/usr/bin/env python3
"""
C784: Merkle Tree Odd-Leaf Duplication Collision (CVE-2012-2459)
==================================================================
Duplicating the last node on odd-length Merkle layers causes distinct
leaf lists [A, B, C] and [A, B, C, C] to produce the exact same root.
Control: committing to leaf count H(len(leaves) || root) rejects [A, B, C, C] (0/5).

Primitive : merkle tree odd leaf duplication
Technique : C784: Merkle Tree Odd-Leaf Duplication Collision (CVE-2012-2459)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c784_merkle_tree_odd_leaf_duplication.py
Control   : committing to leaf count H(len(leaves) || root) rejects [A, B, C, C] (0/5).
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


def merkle_root_dup(leaves: list[bytes]) -> bytes:
    layer = list(leaves)
    while len(layer) > 1:
        if len(layer) % 2 == 1:
            layer.append(layer[-1])
        layer = [hashlib.sha256(layer[i] + layer[i + 1]).digest() for i in range(0, len(layer), 2)]
    return layer[0]


def merkle_root_strict(leaves: list[bytes]) -> bytes:
    return hashlib.sha256(len(leaves).to_bytes(4, "big") + merkle_root_dup(leaves)).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10784)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a, b, c = rng.randbytes(32), rng.randbytes(32), rng.randbytes(32)
        if hmac.compare_digest(merkle_root_dup([a, b, c]), merkle_root_dup([a, b, c, c])):
            recovered += 1
        if hmac.compare_digest(merkle_root_strict([a, b, c]), merkle_root_strict([a, b, c, c])):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C784 Merkle Odd-Leaf Duplication: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
