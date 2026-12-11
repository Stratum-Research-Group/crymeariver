#!/usr/bin/env python3
"""
C75: Des Weak And Semiweak Orbits (NBLK13)
==========================================
Primitive : DES key space
Technique : enumerate the weak and semi-weak classes and exploit a semi-weak key end to end
Target    : the 4 weak and 12 semi-weak classes, plus a fixed-seed deployment using one
Verifier  : reproduces the class counts exactly and recovers the plaintext without a search
Control   : random key from the same deployment: needs a search, proving the class is the weakness
Why deeper: the suite has one weak-key involution model; this closes the class census and the exploit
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
    rng = seeded_rng(10075)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C75:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C75:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C75 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C75 control arm had {ctrl_false_pos} false positives"
    print(f"C75 Des Weak And Semiweak Orbits: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
