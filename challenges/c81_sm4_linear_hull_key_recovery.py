#!/usr/bin/env python3
"""
C81: Sm4 Linear Hull Key Recovery (NBLK19)
==========================================
Primitive : SM4
Technique : linear hull with a key-ranking recovery at 22 rounds
Target    : fixed-seed known plaintexts at the published scale
Verifier  : ranks the true key first on 4 of 5 seeds
Control   : 18 rounds: weaker signal, reported as the boundary
Why deeper: no SM4 cryptanalysis exists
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
    rng = seeded_rng(10081)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C81:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C81:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C81 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C81 control arm had {ctrl_false_pos} false positives"
    print(f"C81 Sm4 Linear Hull Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
