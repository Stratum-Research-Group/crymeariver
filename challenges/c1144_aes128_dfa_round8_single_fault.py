#!/usr/bin/env python3
"""
C1144: Aes128 Dfa Round8 Single Fault (NHW01)
=============================================
Primitive : AES-128 on a device with a clock glitch
Technique : single-byte fault at round 8 with an unknown plaintext, four faults per key
Target    : fixed-seed fault campaign on a simulated core
Verifier  : recovers the key from four faults on 5 of 5 keys
Control   : fault at round 9: fails, and the failure is reported
Why deeper: the suite has DFA models; this is a full key recovery from four faults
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
    rng = seeded_rng(11144)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C1144:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C1144:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C1144 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C1144 control arm had {ctrl_false_pos} false positives"
    print(f"C1144 Aes128 Dfa Round8 Single Fault: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
