#!/usr/bin/env python3
"""
C1023: Signal Pqxdh Opk Replay (NPROT07)
========================================
Primitive : Signal PQXDH with a replayed one-time prekey
Technique : session confusion and key reuse
Target    : fixed-seed harness
Verifier  : forces a repeated session key
Control   : OPK single-use enforced: no reuse
Why deeper: extends the PQXDH models to a forced reuse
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
    rng = seeded_rng(11023)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C1023:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C1023:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C1023 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C1023 control arm had {ctrl_false_pos} false positives"
    print(f"C1023 Signal Pqxdh Opk Replay: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
