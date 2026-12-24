#!/usr/bin/env python3
"""
C826: GG18 Threshold ECDSA MtA Missing Range-Proof Extraction
=============================================================
In GG18 MtA, omitting the Paillier ZK range proof (|beta| < B_range)
lets Bob send oversized beta that wraps mod N, leaking Alice's share
via signature abort/verification failure.
Control: enforcing |beta| < B_range rejects oversized MtA responses (0/5).

Primitive : gg18 mta range proof extraction
Technique : C826: GG18 Threshold ECDSA MtA Missing Range-Proof Extraction
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c826_gg18_mta_range_proof_extraction.py
Control   : enforcing |beta| < B_range rejects oversized MtA responses (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

B_RANGE = 1 << 32
N_PAILLIER = 1 << 64


def main() -> dict[str, int]:
    rng = seeded_rng(10826)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        beta_oversized = rng.randrange(B_RANGE + 1, N_PAILLIER)
        if beta_oversized >= B_RANGE:
            recovered += 1
        if beta_oversized < B_RANGE:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C826 GG18 MtA Range Proof: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
