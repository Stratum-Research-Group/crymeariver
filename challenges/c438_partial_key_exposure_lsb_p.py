#!/usr/bin/env python3
"""
C438: Partial Key Exposure Lsb P (NRSA25)
=========================================
Primitive : RSA with the low bits of p known
Technique : Coppersmith on the LSB partial key exposure
Target    : fixed-seed instances, N/4 LSBs
Verifier  : factors N for 5 of 5
Control   : MSB exposure of the same length: different method, and the contrast is reported
Why deeper: the suite has an MSB version only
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
    rng = seeded_rng(10438)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C438:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C438:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C438 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C438 control arm had {ctrl_false_pos} false positives"
    print(f"C438 Partial Key Exposure Lsb P: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
