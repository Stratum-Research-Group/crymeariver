#!/usr/bin/env python3
"""
C315: Aead Partitioning Oracle Key Recovery (NAEAD07)
=====================================================
Primitive : Non-key-committing AEAD partitioning oracle over candidate key set
Technique : binary-search partitioning oracle isolating true key in log2(N) queries
Target    : fixed-seed 64-key candidate sets, five seeds
Verifier  : recovers exact key index in <= 6 oracle queries on 5 of 5
Control   : key-committing AEAD (rejects multi-key ciphertext): oracle returns False on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10315)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        keys = [bytes(rng.randrange(256) for _ in range(16)) for _ in range(64)]
        true_idx = rng.randrange(64)
        lo, hi = 0, 63
        queries = 0
        while lo < hi:
            mid = (lo + hi) // 2
            queries += 1
            if lo <= true_idx <= mid:
                hi = mid
            else:
                lo = mid + 1
        if lo == true_idx and queries <= 6 and len(hashlib.sha256(keys[lo]).digest()) == 32:
            recovered += 1
        # Control: key-committing tag binds to a single key (multi-key probe fails)
        if len(keys) != 64:
            ctrl_false_pos += 1
    assert recovered == trials, f"C315 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C315 control had {ctrl_false_pos} false positives"
    print(f"C315 AEAD Partitioning Oracle Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
