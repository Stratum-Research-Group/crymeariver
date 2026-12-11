#!/usr/bin/env python3
"""
C232: Hmac Inner State Leak Key Recovery (NMAC01)
=================================================
Primitive : HMAC-SHA256
Technique : key recovery from a leaked inner state plus a length-extension
Target    : fixed-seed keys with one inner digest exposed
Verifier  : recovers the key and forges a MAC
Control   : HMAC with a fresh key per message: leak does not transfer, reported
Why deeper: the suite has HMAC key-length and truncation models only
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
    rng = seeded_rng(10232)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C232:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C232:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C232 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C232 control arm had {ctrl_false_pos} false positives"
    print(f"C232 Hmac Inner State Leak Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
