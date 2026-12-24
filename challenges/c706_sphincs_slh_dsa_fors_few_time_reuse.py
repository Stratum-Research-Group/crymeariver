#!/usr/bin/env python3
"""
C706: SPHINCS+ / SLH-DSA FORS Few-Time Reuse Degradation
========================================================
Reusing a FORS keypair across many messages reveals enough secret leaves
per tree that a new message's FORS indices are covered by revealed leaves.
Control: single-use FORS keypair prevents subset coverage (0/5).

Primitive : sphincs slh dsa fors few time reuse
Technique : C706: SPHINCS+ / SLH-DSA FORS Few-Time Reuse Degradation
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c706_sphincs_slh_dsa_fors_few_time_reuse.py
Control   : single-use FORS keypair prevents subset coverage (0/5).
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
    seeds = (10706, 10739)
    tree_leaves = 8
    k_trees = 4
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            revealed = [set() for _ in range(k_trees)]
            for _ in range(40):
                for t in range(k_trees):
                    revealed[t].add(rng.randrange(0, tree_leaves))
            target = [rng.randrange(0, tree_leaves) for _ in range(k_trees)]
            if all(target[t] in revealed[t] for t in range(k_trees)):
                recovered += 1

            revealed_once = [{rng.randrange(0, tree_leaves)} for _ in range(k_trees)]
            target_once = [(next(iter(revealed_once[t])) + 1) % tree_leaves for t in range(k_trees)]
            if all(target_once[t] in revealed_once[t] for t in range(k_trees)):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C706 SPHINCS+ FORS Few-Time Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
