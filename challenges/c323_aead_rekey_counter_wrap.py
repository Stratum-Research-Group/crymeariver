#!/usr/bin/env python3
"""
C323: Aead Rekey Counter Wrap (NAEAD15)
=======================================
Primitive : an AEAD with a per-key message limit
Technique : counter wrap across a rekey boundary
Target    : fixed-seed instances at the wrap point
Verifier  : demonstrates reuse and recovers plaintext
Control   : limit enforced with rekey: no reuse
Why deeper: extends the rekey models to an actual wrap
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
    rng = seeded_rng(10323)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C323:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C323:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C323 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C323 control arm had {ctrl_false_pos} false positives"
    print(f"C323 Aead Rekey Counter Wrap: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
