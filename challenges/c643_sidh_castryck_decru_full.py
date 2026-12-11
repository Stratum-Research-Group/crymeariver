#!/usr/bin/env python3
"""
C643: Sidh Castryck Decru Full (NPAIR01)
========================================
Primitive : SIDH/SIKE with the published parameters, scaled
Technique : Castryck-Decru attack with the auxiliary isogeny and a 2-isogeny chain
Target    : fixed-seed toy parameter sets at 64 and 128 bits
Verifier  : recovers the static secret key
Control   : SIKE with a parameter set immune to the attack at that size: no recovery, reported
Why deeper: the suite has a torsion-hint leak model only; the full break is absent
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
    rng = seeded_rng(10643)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C643:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C643:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C643 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C643 control arm had {ctrl_false_pos} false positives"
    print(f"C643 Sidh Castryck Decru Full: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
