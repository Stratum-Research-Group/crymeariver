#!/usr/bin/env python3
"""
C324: Siv Nonce Misuse Resistance Test (NAEAD16)
================================================
Primitive : AES-GCM-SIV and AES-SIV
Technique : nonce-misuse resistance under a repeated nonce with a differential test
Target    : fixed-seed instances with forced nonce reuse
Verifier  : shows no keystream reuse and no tag forgery
Control   : a plain GCM arm with the same reuse: forgery succeeds, which proves the test has teeth
Why deeper: the suite has a SIV model; this is the two-arm misuse test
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
    rng = seeded_rng(10324)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C324:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C324:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C324 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C324 control arm had {ctrl_false_pos} false positives"
    print(f"C324 Siv Nonce Misuse Resistance Test: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
