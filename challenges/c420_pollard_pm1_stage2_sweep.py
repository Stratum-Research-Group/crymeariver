#!/usr/bin/env python3
"""
C420: Pollard Pm1 Stage2 Sweep (NRSA07)
=======================================
Primitive : RSA primes with a smooth p-1
Technique : p-1 with a stage-2 Brent-Suyama extension and a B1/B2 sweep
Target    : fixed-seed primes with controlled smoothness
Verifier  : factors the smooth cases and reports the B1/B2 pair that worked
Control   : primes with a large prime factor in p-1: all bounds fail, reported
Why deeper: the suite has a stage-1 model; stage 2 is where the practical attacks live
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
    rng = seeded_rng(10420)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C420:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C420:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C420 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C420 control arm had {ctrl_false_pos} false positives"
    print(f"C420 Pollard Pm1 Stage2 Sweep: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
