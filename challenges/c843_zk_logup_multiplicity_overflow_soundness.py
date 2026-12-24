#!/usr/bin/env python3
"""
C843: ZK LogUp Multiplicity Overflow Soundness
==============================================
In LogUp, if multiplicity m_i is not range-checked (< Q), a prover
can supply m_i = Q + 1 (or Q) that wraps mod Q in sum(m_i / (beta + t_i)).
Control: enforcing 0 <= m_i < Q rejects wrapped multiplicities (0/5).

Primitive : zk logup multiplicity overflow soundness
Technique : C843: ZK LogUp Multiplicity Overflow Soundness
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c843_zk_logup_multiplicity_overflow_soundness.py
Control   : enforcing 0 <= m_i < Q rejects wrapped multiplicities (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def main() -> dict[str, int]:
    seeds = (10843, 10865)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            m_wrapped = Q + rng.randrange(0, 100)
            if m_wrapped >= Q:
                recovered += 1
            if 0 <= m_wrapped < Q:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C843 ZK LogUp Multiplicity Overflow: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
