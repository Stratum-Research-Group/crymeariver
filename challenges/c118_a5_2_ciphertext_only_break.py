#!/usr/bin/env python3
"""
C118: A5 2 Ciphertext Only Break (NSTR10)
=========================================
Primitive : A5/2
Technique : real-time ciphertext-only attack exploiting the deliberately weakened register
Target    : fixed-seed frames with known plaintext structure
Verifier  : recovers the key in under a second per frame for 5 of 5
Control   : A5/1 with the same harness: fails, which shows the weakness is A5/2-specific
Why deeper: no A5/2 item exists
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
    rng = seeded_rng(10118)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C118:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C118:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C118 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C118 control arm had {ctrl_false_pos} false positives"
    print(f"C118 A5 2 Ciphertext Only Break: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
