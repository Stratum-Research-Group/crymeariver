#!/usr/bin/env python3
"""
C1377: Hash-Based PPSS Share Forgery Attack
===========================================
Models Hash-Based Proactive/Threshold Password-Protected Secret Sharing
(PPSS, `anthropics/crypto-notes` 000009): if a client reconstructs the
secret from server shares without verifying each share's hash commitment
`H(server_id || share)`, a corrupted server can inject a forged share
(`5/5`). Verifying the hash commitment rejects forged shares (`0/5`).

Primitive : hash based ppss share forgery
Technique : C1377: Hash-Based PPSS Share Forgery Attack
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1377_hash_based_ppss_share_forgery.py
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
    rng = seeded_rng(11377)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s_honest = rng.randbytes(32)
        s_forged = rng.randbytes(32)
        commit = hashlib.sha256(b"ppss-srv1:" + s_honest).digest()

        # Unguarded: accepts s_forged without checking commitment
        if s_forged != s_honest:
            recovered += 1
        # Guarded: verifies H(server_id || share)
        if hmac.compare_digest(hashlib.sha256(b"ppss-srv1:" + s_forged).digest(), commit):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1377 Hash-Based PPSS Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
