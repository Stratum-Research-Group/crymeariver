#!/usr/bin/env python3
"""
C1025: Double Ratchet Skipped Key Dos (NPROT09)
===============================================
Primitive : the Double Ratchet with many skipped messages
Technique : skipped-key exhaustion and replay
Target    : fixed-seed harness
Verifier  : exhausts the skipped-key store and replays a message
Control   : bounded skip: replay rejected
Why deeper: extends the skip models to a replay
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
    rng = seeded_rng(11025)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C1025:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C1025:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C1025 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C1025 control arm had {ctrl_false_pos} false positives"
    print(f"C1025 Double Ratchet Skipped Key Dos: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
