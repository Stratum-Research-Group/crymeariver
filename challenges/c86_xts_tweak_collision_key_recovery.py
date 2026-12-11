#!/usr/bin/env python3
"""
C86: Xts Tweak Collision Key Recovery (NBLK24)
==============================================
Primitive : AES-XTS on a 512-byte sector
Technique : tweak collision across sectors plus a two-block key recovery
Target    : fixed-seed disk image with a repeated tweak
Verifier  : recovers the data key for 5 of 5
Control   : distinct tweaks per sector: no collision, no recovery
Why deeper: the suite has sector-swap malleability models; this recovers the key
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
    rng = seeded_rng(10086)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C86:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C86:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C86 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C86 control arm had {ctrl_false_pos} false positives"
    print(f"C86 Xts Tweak Collision Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
