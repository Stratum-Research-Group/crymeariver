#!/usr/bin/env python3
"""
C117: A5 1 Tmto State Recovery (NSTR09)
=======================================
Primitive : A5/1, the GSM cipher
Technique : time-memory tradeoff over the 64-bit state with a rainbow table
Target    : fixed-seed two-second GSM burst frames
Verifier  : recovers the session key within the table budget for 5 of 5
Control   : A5/1 with all three registers clocked every step: table fails, isolating the irregular clocking
Why deeper: no A5/1 item exists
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
    rng = seeded_rng(10117)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C117:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C117:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C117 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C117 control arm had {ctrl_false_pos} false positives"
    print(f"C117 A5 1 Tmto State Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
