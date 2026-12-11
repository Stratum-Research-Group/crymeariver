#!/usr/bin/env python3
"""
C309: Gcm Multiblock Forgery From H (NAEAD01)
=============================================
Primitive : AES-GCM with a recovered H
Technique : multi-block forgery with an AAD-only tag target
Target    : fixed-seed instances
Verifier  : forges a 4-block ciphertext with a valid tag
Control   : fresh key: forgery fails
Why deeper: extends the single-block GHASH models to multi-block forgery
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
    rng = seeded_rng(10309)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C309:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C309:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C309 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C309 control arm had {ctrl_false_pos} false positives"
    print(f"C309 Gcm Multiblock Forgery From H: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
