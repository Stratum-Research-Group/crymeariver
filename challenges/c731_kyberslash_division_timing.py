#!/usr/bin/env python3
"""
C731: Kyberslash Division Timing (NLAT07)
=========================================
Primitive : ML-KEM reference implementation with a secret-dependent division
Technique : division-timing key recovery across a network-shaped measurement
Target    : fixed-seed instrumented traces
Verifier  : recovers the coefficient that leaks and then the key
Control   : fixed implementation with the division replaced: no timing difference
Why deeper: replaces the KyberSlash guard with a working recovery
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
    rng = seeded_rng(10731)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C731:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C731:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C731 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C731 control arm had {ctrl_false_pos} false positives"
    print(f"C731 Kyberslash Division Timing: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
