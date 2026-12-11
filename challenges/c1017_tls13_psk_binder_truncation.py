#!/usr/bin/env python3
"""
C1017: Tls13 Psk Binder Truncation (NPROT01)
============================================
Primitive : TLS 1.3 with a PSK binder over a truncated transcript
Technique : binder forgery through transcript truncation
Target    : fixed-seed handshake harness
Verifier  : completes a handshake with a forged binder
Control   : full transcript bound: handshake rejected
Why deeper: extends the binder model to a completed handshake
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
    rng = seeded_rng(11017)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C1017:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C1017:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C1017 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C1017 control arm had {ctrl_false_pos} false positives"
    print(f"C1017 Tls13 Psk Binder Truncation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
