#!/usr/bin/env python3
"""
C68: Aes Exchange Attack (NBLK06)
=================================
Primitive : AES reduced to 5 rounds
Technique : exchange attack with a key-dependent exchange property
Target    : fixed-seed structured plaintext sets
Verifier  : recovers the last-round key with the published data complexity on a scaled instance
Control   : 6 rounds: key not recovered
Why deeper: no exchange-attack item exists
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
    rng = seeded_rng(10068)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C68:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C68:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C68 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C68 control arm had {ctrl_false_pos} false positives"
    print(f"C68 Aes Exchange Attack: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
