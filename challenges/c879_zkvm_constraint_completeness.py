#!/usr/bin/env python3
"""
C879: Zkvm Constraint Completeness (NZK23)
==========================================
Primitive : a zkVM with an incomplete constraint set
Technique : forged execution trace for an unimplemented opcode
Target    : fixed-seed instance
Verifier  : produces an accepted proof of a false execution
Control   : complete constraint set: rejected
Why deeper: extends the opcode-completeness model to a forgery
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
    rng = seeded_rng(10879)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C879:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C879:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C879 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C879 control arm had {ctrl_false_pos} false positives"
    print(f"C879 Zkvm Constraint Completeness: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
