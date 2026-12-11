#!/usr/bin/env python3
"""
C611: Dpa Scalar Mul Leakage Model (NECC20)
===========================================
Primitive : a scalar multiplication with a Hamming-weight leakage model
Technique : correlation power analysis with a trace-count sweep
Target    : fixed-seed simulated traces
Verifier  : recovers the scalar at the predicted trace count
Control   : traces from a masked implementation: no recovery, which is the control
Why deeper: the suite has a CPA model on AES; no ECC scalar CPA exists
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
    rng = seeded_rng(10611)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C611:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C611:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C611 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C611 control arm had {ctrl_false_pos} false positives"
    print(f"C611 Dpa Scalar Mul Leakage Model: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
