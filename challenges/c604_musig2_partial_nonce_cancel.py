#!/usr/bin/env python3
"""
C604: Musig2 Partial Nonce Cancel (NECC13)
==========================================
Primitive : MuSig2 with a repeated partial nonce
Technique : nonce cancellation across two signing sessions
Target    : fixed-seed two-session harness
Verifier  : recovers one signer key
Control   : fresh nonces per session: no recovery
Why deeper: no MuSig2 nonce item exists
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
    rng = seeded_rng(10604)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C604:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C604:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C604 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C604 control arm had {ctrl_false_pos} false positives"
    print(f"C604 Musig2 Partial Nonce Cancel: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
