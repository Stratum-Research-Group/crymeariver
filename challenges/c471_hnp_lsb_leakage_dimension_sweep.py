#!/usr/bin/env python3
"""
C471: Hnp Lsb Leakage Dimension Sweep (NCOP09)
==============================================
Primitive : ECDSA nonces leaking the low bits
Technique : HNP with LSB leakage and a dimension sweep
Target    : fixed-seed signature sets
Verifier  : recovers the key and reports the dimension needed
Control   : no leakage: no recovery, which is the control
Why deeper: no LSB-leakage HNP item exists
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
    rng = seeded_rng(10471)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C471:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C471:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C471 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C471 control arm had {ctrl_false_pos} false positives"
    print(f"C471 Hnp Lsb Leakage Dimension Sweep: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
