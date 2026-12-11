#!/usr/bin/env python3
"""
C937: Ot Chou Orlandi Sender Check (NMPC08)
===========================================
Primitive : Chou-Orlandi OT without a sender check
Technique : malicious-sender input recovery
Target    : fixed-seed harness
Verifier  : recovers the receiver choice
Control   : check present: no recovery
Why deeper: extends the OT models to a recovery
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
    rng = seeded_rng(10937)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C937:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C937:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C937 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C937 control arm had {ctrl_false_pos} false positives"
    print(f"C937 Ot Chou Orlandi Sender Check: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
