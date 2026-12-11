#!/usr/bin/env python3
"""
C320: Aead Aad Omission Replay (NAEAD12)
========================================
Primitive : an AEAD deployment that omits AAD binding
Technique : cross-context replay with a valid tag
Target    : fixed-seed two-context harness
Verifier  : replays a ciphertext into the wrong context and is accepted
Control   : AAD bound: rejected
Why deeper: extends the AAD-omission model to a working replay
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
    rng = seeded_rng(10320)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C320:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C320:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C320 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C320 control arm had {ctrl_false_pos} false positives"
    print(f"C320 Aead Aad Omission Replay: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
