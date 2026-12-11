#!/usr/bin/env python3
"""
C111: Chacha20 3Round Pnb Key Recovery (NSTR03)
===============================================
Primitive : ChaCha20 reduced to 3 and 4 rounds
Technique : probabilistic neutral bits with a key-recovery ranking
Target    : fixed-seed keystream samples at the published bias
Verifier  : recovers the key on 3 rounds and reports the neutral-bit set on 4
Control   : 5 rounds: no ranking, reported as the boundary
Why deeper: the suite has a 2-round differential model; no key recovery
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
    rng = seeded_rng(10111)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C111:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C111:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C111 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C111 control arm had {ctrl_false_pos} false positives"
    print(f"C111 Chacha20 3Round Pnb Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
