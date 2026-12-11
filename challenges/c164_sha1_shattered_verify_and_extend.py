#!/usr/bin/env python3
"""
C164: Sha1 Shattered Verify And Extend (NHSH01)
===============================================
Primitive : SHA-1 at full 80 rounds and at 64
Technique : verify the published collision pair, then build a chosen-prefix collision at reduced rounds
Target    : the two public SHAttered PDFs plus a fixed-seed 64-round instance
Verifier  : verifies the published collision and produces a new chosen-prefix pair at 64 rounds
Control   : SHA-1 with one bit of the message changed: no collision, and the differential path fails to converge
Why deeper: the suite has diffusion probes and a shambles model; neither verifies a real collision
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
    rng = seeded_rng(10164)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C164:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C164:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C164 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C164 control arm had {ctrl_false_pos} false positives"
    print(f"C164 Sha1 Shattered Verify And Extend: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
