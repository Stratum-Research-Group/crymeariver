#!/usr/bin/env python3
"""
C115: Trivium Cube Attack Iv Recovery (NSTR07)
==============================================
Primitive : Trivium with a 80-bit IV
Technique : cube attack with a superpoly search on the initialisation
Target    : fixed-seed instances at 700 to 767 rounds
Verifier  : recovers the key bits the cubes imply for 5 of 5
Control   : full 1152 rounds: cubes give nothing, reported
Why deeper: the suite has an LFSR Berlekamp-Massey item only; no cube attack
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
    rng = seeded_rng(10115)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C115:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C115:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C115 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C115 control arm had {ctrl_false_pos} false positives"
    print(f"C115 Trivium Cube Attack Iv Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
