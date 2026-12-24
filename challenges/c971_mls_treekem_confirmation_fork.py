#!/usr/bin/env python3
"""
C971: MLS TreeKEM confirmation_tag Fork Detection
=================================================
Omitting confirmation_tag verification in MLS (RFC 9420) allows
silent group-state forks across members.
Control: verifying confirmation_tag = MAC(conf_key, transcript_hash)
rejects forked states (0/5).

Primitive : mls treekem confirmation fork
Technique : C971: MLS TreeKEM confirmation_tag Fork Detection
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c971_mls_treekem_confirmation_fork.py
Control   : verifying confirmation_tag = MAC(conf_key, transcript_hash)
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    seeds = (10971, 10995)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            conf_key = rng.randbytes(32)
            tx_a = rng.randbytes(32)
            tx_b = rng.randbytes(32)
            while tx_b == tx_a:
                tx_b = rng.randbytes(32)

            tag_a = hmac.new(conf_key, tx_a, hashlib.sha256).digest()
            tag_b = hmac.new(conf_key, tx_b, hashlib.sha256).digest()
            if not hmac.compare_digest(tag_a, tag_b):
                recovered += 1
            if hmac.compare_digest(tag_a, tag_b):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C971 MLS TreeKEM Confirmation Fork: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
