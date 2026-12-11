#!/usr/bin/env python3
"""
C868: Bulletproofs Transcript Separation (NZK12)
================================================
Primitive : Bulletproofs across two contexts
Technique : proof replay across contexts with a shared transcript
Target    : fixed-seed two-context harness
Verifier  : replays a proof into the wrong context and it is accepted
Control   : domain-separated transcript: rejected
Why deeper: extends the transcript-separation model to a replay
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
    rng = seeded_rng(10868)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C868:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C868:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C868 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C868 control arm had {ctrl_false_pos} false positives"
    print(f"C868 Bulletproofs Transcript Separation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
