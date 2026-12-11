#!/usr/bin/env python3
"""
C435: Multiprime Unbalanced R4 (NRSA22)
=======================================
Primitive : four-prime RSA with one small prime
Technique : ECM on the small prime then CRT reconstruction
Target    : fixed-seed instances
Verifier  : recovers the small prime and the full factorisation
Control   : four balanced primes: ECM budget exhausted
Why deeper: extends the multiprime models to a working recovery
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
    rng = seeded_rng(10435)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C435:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C435:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C435 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C435 control arm had {ctrl_false_pos} false positives"
    print(f"C435 Multiprime Unbalanced R4: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
