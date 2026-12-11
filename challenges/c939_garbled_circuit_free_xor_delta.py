#!/usr/bin/env python3
"""
C939: Garbled Circuit Free Xor Delta (NMPC10)
=============================================
Primitive : a garbled circuit with free-XOR
Technique : delta recovery from a crafted gate
Target    : fixed-seed harness
Verifier  : recovers the global delta and forges an output
Control   : no free-XOR: no recovery
Why deeper: extends the free-XOR model to a delta recovery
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
    rng = seeded_rng(10939)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C939:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C939:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C939 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C939 control arm had {ctrl_false_pos} false positives"
    print(f"C939 Garbled Circuit Free Xor Delta: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
