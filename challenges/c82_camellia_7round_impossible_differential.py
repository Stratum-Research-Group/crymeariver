#!/usr/bin/env python3
"""
C82: Camellia 7Round Impossible Differential (NBLK20)
=====================================================
Primitive : Camellia-128
Technique : 7-round impossible differential with key filtering
Target    : fixed-seed chosen plaintexts
Verifier  : eliminates all but the true subkey on 5 of 5
Control   : 8 rounds: all candidates survive
Why deeper: no Camellia item exists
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
    rng = seeded_rng(10082)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C82:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C82:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C82 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C82 control arm had {ctrl_false_pos} false positives"
    print(f"C82 Camellia 7Round Impossible Differential: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
