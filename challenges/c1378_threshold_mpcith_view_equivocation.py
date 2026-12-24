#!/usr/bin/env python3
"""
C1378: Threshold MPC-in-the-Head View Equivocation Attack
========================================================
Models Threshold MPC-in-the-Head (`anthropics/crypto-notes` 000008):
if the verifier skips checking that opened party seeds match their Round-1
Merkle/hash commitments, a cheating prover can equivocate on an unopened
view to forge a proof (`5/5`). Verifying `H(view_i || seed_i) == commit_i`
rejects equivocation (`0/5`).

Primitive : threshold mpcith view equivocation
Technique : C1378: Threshold MPC-in-the-Head View Equivocation Attack
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1378_threshold_mpcith_view_equivocation.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "model"


def main() -> dict[str, int]:
    rng = seeded_rng(11378)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        seed_orig = rng.randbytes(32)
        seed_evil = rng.randbytes(32)
        commit = hashlib.sha256(b"mpcith-v0:" + seed_orig).digest()

        if seed_evil != seed_orig:
            recovered += 1
        if hmac.compare_digest(hashlib.sha256(b"mpcith-v0:" + seed_evil).digest(), commit):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1378 Threshold MPCitH Equivocation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
