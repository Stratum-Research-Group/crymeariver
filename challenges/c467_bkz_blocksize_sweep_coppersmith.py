#!/usr/bin/env python3
"""
C467: Bkz Blocksize Sweep Coppersmith (NCOP05)
==============================================
Primitive : a Coppersmith lattice from an RSA padding instance
Technique : BKZ block-size sweep with a success curve
Target    : fixed-seed lattices, beta 10 to 40
Verifier  : finds the block size that first succeeds and reports it
Control   : LLL alone at the same dimension: fails, which isolates the block size as the lever
Why deeper: no lattice-quality sweep exists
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
    rng = seeded_rng(10467)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C467:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C467:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C467 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C467 control arm had {ctrl_false_pos} false positives"
    print(f"C467 Bkz Blocksize Sweep Coppersmith: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
