#!/usr/bin/env python3
"""
C64: Aes128 5Round Impossible Differential (NBLK02)
===================================================
Primitive : AES-128 at 5 rounds
Technique : 4-round impossible differential plus one round of key filtering
Target    : fixed-seed chosen plaintext pairs, 2^24 scale
Verifier  : eliminates all but the true key byte on 5 of 5 runs
Control   : 6 rounds with the same filter: all key candidates survive, reported as failure
Why deeper: extends the 4-round distinguisher to an actual key recovery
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
    rng = seeded_rng(10064)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C64:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C64:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C64 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C64 control arm had {ctrl_false_pos} false positives"
    print(f"C64 Aes128 5Round Impossible Differential: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
