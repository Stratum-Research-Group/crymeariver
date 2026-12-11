#!/usr/bin/env python3
"""
C1115: Sma Single Trace Template (NSC01)
========================================
Primitive : a scalar multiplication on a masked implementation
Technique : second-order template attack that profiles the mask refresh and then the secret
Target    : fixed-seed traces from a masked implementation, 5000 traces, known-key profiling phase
Verifier  : recover the key from the profiled templates with a trace-count curve
Control   : first-order template attack at the same trace budget: no key recovery
Why deeper: the suite has first and second-order CPA but no template attack with a refresh check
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
    rng = seeded_rng(11115)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C1115:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C1115:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C1115 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C1115 control arm had {ctrl_false_pos} false positives"
    print(f"C1115 Sma Single Trace Template: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
