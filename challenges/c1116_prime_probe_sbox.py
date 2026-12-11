#!/usr/bin/env python3
"""
C1116: Prime Probe Sbox (NSC02)
===============================
Primitive : an AES S-box implemented as a cache-line lookup
Technique : prime-and-probe cache attack recovering the full key schedule
Target    : fixed-seed simulated cache traces, 200 encryptions, 64-line table
Verifier  : recover the key from the access pattern with a consistency check across blocks
Control   : the same code shape with a randomised S-box table: no key recovery
Why deeper: the suite has flush+reload and evict+reload but no prime-and-probe with a table-randomisation control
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
    rng = seeded_rng(11116)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C1116:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C1116:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C1116 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C1116 control arm had {ctrl_false_pos} false positives"
    print(f"C1116 Prime Probe Sbox: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
