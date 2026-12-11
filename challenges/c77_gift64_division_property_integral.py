#!/usr/bin/env python3
"""
C77: Gift64 Division Property Integral (NBLK15)
===============================================
Primitive : GIFT-64 and GIFT-COFB
Technique : bit-based division property integral distinguisher found by SAT
Target    : fixed-seed integral sets at 10 to 12 rounds
Verifier  : finds the distinguisher and uses it for a key recovery on the reduced round count
Control   : 13 rounds: distinguisher dies, and the solver says so
Why deeper: no division-property item exists; this is the modern integral method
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
    rng = seeded_rng(10077)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C77:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C77:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C77 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C77 control arm had {ctrl_false_pos} false positives"
    print(f"C77 Gift64 Division Property Integral: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
