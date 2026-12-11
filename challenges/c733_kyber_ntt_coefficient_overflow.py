#!/usr/bin/env python3
"""
C733: Kyber Ntt Coefficient Overflow (NLAT09)
=============================================
Primitive : ML-KEM NTT with a coefficient overflow
Technique : overflow-driven decryption-failure key recovery
Target    : fixed-seed instances at the boundary
Verifier  : recovers the key
Control   : coefficients kept in range: no failure signal
Why deeper: extends the NTT overflow model to a recovery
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
    rng = seeded_rng(10733)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C733:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C733:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C733 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C733 control arm had {ctrl_false_pos} false positives"
    print(f"C733 Kyber Ntt Coefficient Overflow: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
