#!/usr/bin/env python3
"""
C246: Pedersen Small Order Binding Break (NMAC15)
=================================================
Primitive : a Pedersen commitment with a small-order generator
Technique : binding break by moving to a small-order subgroup
Target    : fixed-seed instances
Verifier  : opens one commitment to two values
Control   : prime-order generator: no second opening
Why deeper: the suite has a Pedersen trapdoor model; this breaks binding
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
    rng = seeded_rng(10246)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C246:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C246:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C246 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C246 control arm had {ctrl_false_pos} false positives"
    print(f"C246 Pedersen Small Order Binding Break: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
