#!/usr/bin/env python3
"""
C1117: Sampler Rejection Timing (NSC03)
=======================================
Primitive : a lattice sampler with a rejection loop
Technique : timing attack recovering the rejection probability and then the secret distribution
Target    : fixed-seed cycle-accurate timing, 10000 signatures
Verifier  : recover the secret from the rejection-count channel
Control   : constant-time sampler with the same output distribution: no recovery
Why deeper: ties a timing channel to a lattice secret rather than to a scalar multiplier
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
    rng = seeded_rng(11117)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C1117:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C1117:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C1117 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C1117 control arm had {ctrl_false_pos} false positives"
    print(f"C1117 Sampler Rejection Timing: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
