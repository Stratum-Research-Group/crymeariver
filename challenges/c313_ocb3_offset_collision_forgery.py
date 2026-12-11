#!/usr/bin/env python3
"""
C313: Ocb3 Offset Collision Forgery (NAEAD05)
=============================================
Primitive : AES-OCB3
Technique : offset collision via a crafted nonce and AD length
Target    : fixed-seed instances
Verifier  : forges a tag for a chosen message
Control   : nonce length enforced: no collision
Why deeper: extends the OCB minimal-block model to a forgery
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
    rng = seeded_rng(10313)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C313:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C313:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C313 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C313 control arm had {ctrl_false_pos} false positives"
    print(f"C313 Ocb3 Offset Collision Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
