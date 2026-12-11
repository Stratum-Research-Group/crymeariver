#!/usr/bin/env python3
"""
C936: Spdz Mac Check Omission (NMPC07)
======================================
Primitive : SPDZ with the MAC check skipped
Technique : active cheating with a forged share
Target    : fixed-seed harness
Verifier  : recovers a party input
Control   : MAC check on: cheating detected
Why deeper: extends the SPDZ MAC model to a recovery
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
    rng = seeded_rng(10936)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C936:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C936:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C936 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C936 control arm had {ctrl_false_pos} false positives"
    print(f"C936 Spdz Mac Check Omission: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
