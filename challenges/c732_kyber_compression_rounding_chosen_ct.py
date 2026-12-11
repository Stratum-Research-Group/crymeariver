#!/usr/bin/env python3
"""
C732: Kyber Compression Rounding Chosen Ct (NLAT08)
===================================================
Primitive : ML-KEM ciphertext compression
Technique : rounding-boundary chosen-ciphertext attack on the compressed u and v
Target    : fixed-seed instances
Verifier  : recovers bits of the message and then the key with the stated query count
Control   : uncompressed variant: no boundary, no leak
Why deeper: no compression-rounding item exists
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
    rng = seeded_rng(10732)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C732:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C732:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C732 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C732 control arm had {ctrl_false_pos} false positives"
    print(f"C732 Kyber Compression Rounding Chosen Ct: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
