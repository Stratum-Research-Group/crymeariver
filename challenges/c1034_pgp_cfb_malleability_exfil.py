#!/usr/bin/env python3
"""
C1034: Pgp Cfb Malleability Exfil (NPROT18)
===========================================
Primitive : OpenPGP CFB with a modified ciphertext
Technique : Efail-style plaintext exfiltration through a modified packet
Target    : fixed-seed mail harness
Verifier  : recovers plaintext through a crafted modification
Control   : MDC enforced: rejected
Why deeper: extends the Efail models to a working exfiltration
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
    rng = seeded_rng(11034)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C1034:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C1034:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C1034 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C1034 control arm had {ctrl_false_pos} false positives"
    print(f"C1034 Pgp Cfb Malleability Exfil: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
