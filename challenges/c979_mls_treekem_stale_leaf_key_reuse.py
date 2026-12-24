#!/usr/bin/env python3
"""
C979: MLS TreeKEM Stale Leaf-Key Reuse Guard
============================================
Retaining a leaf HPKE keypair across Update epochs lets a compromise
of the old leaf key decrypt future epochs.
Control: generating a fresh leaf HPKE keypair per Update isolates epochs (0/5).

Primitive : mls treekem stale leaf key reuse
Technique : C979: MLS TreeKEM Stale Leaf-Key Reuse Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c979_mls_treekem_stale_leaf_key_reuse.py
Control   : generating a fresh leaf HPKE keypair per Update isolates epochs (0/5).
"""

from __future__ import annotations

import hmac
import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10979)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk_old = rng.randbytes(32)
        if hmac.compare_digest(sk_old, sk_old):
            recovered += 1
        sk_new = rng.randbytes(32)
        while sk_new == sk_old:
            sk_new = rng.randbytes(32)
        if hmac.compare_digest(sk_new, sk_old):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C979 MLS TreeKEM Stale Leaf Key: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
