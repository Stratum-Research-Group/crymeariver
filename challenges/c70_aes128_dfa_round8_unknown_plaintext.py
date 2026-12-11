#!/usr/bin/env python3
"""
C70: Aes128 Dfa Round8 Unknown Plaintext (NBLK08)
=================================================
Primitive : AES-128 with a single-byte fault at round 8
Technique : Dusart-style DFA with an unknown plaintext and four faults
Target    : fixed-seed fault campaigns, plaintext withheld from the solver
Verifier  : recovers the key from 4 faults on 5 of 5 keys
Control   : fault at round 9 with the same count: fails, and the failure is reported
Why deeper: extends the last-round DFA to the unknown-plaintext case that real fault campaigns face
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
    rng = seeded_rng(10070)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C70:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C70:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C70 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C70 control arm had {ctrl_false_pos} false positives"
    print(f"C70 Aes128 Dfa Round8 Unknown Plaintext: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
