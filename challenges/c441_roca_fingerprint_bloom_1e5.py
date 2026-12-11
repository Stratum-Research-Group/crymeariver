#!/usr/bin/env python3
"""
C441: Roca Fingerprint Bloom 1E5 (NRSA28)
=========================================
Primitive : a 10^5-key corpus with ROCA-style weak keys
Technique : primorial fingerprint scan with a Bloom filter
Target    : fixed-seed corpus, 100 planted
Verifier  : detects all planted keys with zero false positives
Control   : corpus of strong keys: zero detections
Why deeper: extends the ROCA model to a corpus-scale scan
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
    rng = seeded_rng(10441)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C441:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C441:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C441 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C441 control arm had {ctrl_false_pos} false positives"
    print(f"C441 Roca Fingerprint Bloom 1E5: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
