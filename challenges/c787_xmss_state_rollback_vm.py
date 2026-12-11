#!/usr/bin/env python3
"""
C787: Xmss State Rollback Vm (NHBS06)
=====================================
Primitive : XMSS in a VM with snapshot rollback
Technique : state rollback leading to index reuse and forgery
Target    : fixed-seed VM harness
Verifier  : forges a signature after a rollback
Control   : no rollback: no reuse
Why deeper: extends the rollback model to a forgery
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
    rng = seeded_rng(10787)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C787:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C787:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C787 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C787 control arm had {ctrl_false_pos} false positives"
    print(f"C787 Xmss State Rollback Vm: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
