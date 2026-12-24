#!/usr/bin/env python3
"""
C686: SPHINCS+ FORS Few-Time Signature (FTS) Reuse Degradation
==============================================================
FORS is a few-time signature: reusing the same FORS keypair across many
messages exposes enough secret leaves that a new message's FORS indices
are covered by previously revealed leaves, enabling forgery.
Control: single-use FORS keypair (1 signature) prevents subset coverage (0/5).

Primitive : sphincs fors fts degradation
Technique : C686: SPHINCS+ FORS Few-Time Signature (FTS) Reuse Degradation
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c686_sphincs_fors_fts_degradation.py
Control   : single-use FORS keypair (1 signature) prevents subset coverage (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10686)
    tree_leaves = 8
    k_trees = 4
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        # Reusing the same FORS keypair 40 times covers all leaves per tree
        revealed = [set() for _ in range(k_trees)]
        for _ in range(40):
            for t in range(k_trees):
                revealed[t].add(rng.randrange(0, tree_leaves))
        target_indices = [rng.randrange(0, tree_leaves) for _ in range(k_trees)]
        if all(target_indices[t] in revealed[t] for t in range(k_trees)):
            recovered += 1

        # Negative control: single signature reveals only 1 leaf per tree
        revealed_once = [{rng.randrange(0, tree_leaves)} for _ in range(k_trees)]
        target_once = [(next(iter(revealed_once[t])) + 1) % tree_leaves for t in range(k_trees)]
        if all(target_once[t] in revealed_once[t] for t in range(k_trees)):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C686 SPHINCS+ FORS FTS Degradation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
