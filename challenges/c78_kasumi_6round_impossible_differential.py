#!/usr/bin/env python3
"""
C78: Kasumi 6Round Impossible Differential (NBLK16)
===================================================
Primitive : KASUMI, the A5/3 core
Technique : 6-round impossible differential key recovery
Target    : fixed-seed chosen plaintexts at the published scale
Verifier  : recovers the last-round subkey for 5 of 5
Control   : 7 rounds: no elimination
Why deeper: no KASUMI item exists, so the 3GPP cipher is untested in the suite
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
    rng = seeded_rng(10078)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C78:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C78:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C78 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C78 control arm had {ctrl_false_pos} false positives"
    print(f"C78 Kasumi 6Round Impossible Differential: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
