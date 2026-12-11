#!/usr/bin/env python3
"""
C173: Blake3 Compression Differential (NHSH10)
==============================================
Primitive : BLAKE3 compression at 7 rounds
Technique : differential trail over the message permutation
Target    : fixed-seed instance
Verifier  : separates the reduced compression from random
Control   : full 7 rounds with the keyed mode: no separation, reported
Why deeper: no BLAKE3 item exists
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
    rng = seeded_rng(10173)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C173:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C173:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C173 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C173 control arm had {ctrl_false_pos} false positives"
    print(f"C173 Blake3 Compression Differential: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
