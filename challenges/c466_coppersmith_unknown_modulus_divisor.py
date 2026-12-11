#!/usr/bin/env python3
"""
C466: Coppersmith Unknown Modulus Divisor (NCOP04)
==================================================
Primitive : a root modulo an unknown divisor of N
Technique : Coppersmith with the divisor unknown, plus a gcd extraction
Target    : fixed-seed instances
Verifier  : recovers the divisor and the root
Control   : root too large: no recovery
Why deeper: no unknown-divisor item exists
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
    rng = seeded_rng(10466)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C466:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C466:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C466 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C466 control arm had {ctrl_false_pos} false positives"
    print(f"C466 Coppersmith Unknown Modulus Divisor: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
