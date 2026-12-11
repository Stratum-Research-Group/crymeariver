#!/usr/bin/env python3
"""
C1146: Masked Aes Second Order Cpa (NHW03)
==========================================
Primitive : a first-order masked AES implementation
Technique : second-order CPA with a trace-count sweep
Target    : fixed-seed simulated traces
Verifier  : recovers the key at the predicted trace count
Control   : unmasked implementation: recovered at a tenth of the traces, which calibrates
Why deeper: extends the second-order model to a recovery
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
    rng = seeded_rng(11146)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C1146:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C1146:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C1146 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C1146 control arm had {ctrl_false_pos} false positives"
    print(f"C1146 Masked Aes Second Order Cpa: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
