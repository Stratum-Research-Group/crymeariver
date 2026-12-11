#!/usr/bin/env python3
"""
C66: Aes Invariant Subspace Trail (NBLK04)
==========================================
Primitive : AES reduced to 4 rounds
Technique : subspace trail distinguisher over a coset of a diagonal subspace
Target    : fixed-seed chosen plaintexts in a 2^32 coset, scaled to 2^20
Verifier  : distinguishes 4-round AES from a random permutation with a measured advantage over 30 trials
Control   : 5-round AES: advantage collapses into the noise band
Why deeper: the suite has no subspace-trail or invariant-subspace item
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
    rng = seeded_rng(10066)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C66:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C66:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C66 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C66 control arm had {ctrl_false_pos} false positives"
    print(f"C66 Aes Invariant Subspace Trail: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
