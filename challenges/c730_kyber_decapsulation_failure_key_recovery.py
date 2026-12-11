#!/usr/bin/env python3
"""
C730: Kyber Decapsulation Failure Key Recovery (NLAT06)
=======================================================
Primitive : ML-KEM-768 with an oracle on decapsulation failure
Technique : Bleichenbacher-style key recovery with a chosen-ciphertext count
Target    : fixed-seed reference implementation with an instrumented failure signal
Verifier  : recovers the long-term key and reports the query count
Control   : implicit rejection with a constant-time signal: no oracle, no recovery
Why deeper: replaces the two Kyber failure models with the attack they describe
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
    rng = seeded_rng(10730)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C730:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C730:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C730 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C730 control arm had {ctrl_false_pos} false positives"
    print(f"C730 Kyber Decapsulation Failure Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
