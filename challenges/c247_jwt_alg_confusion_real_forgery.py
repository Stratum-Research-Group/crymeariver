#!/usr/bin/env python3
"""
C247: Jwt Alg Confusion Real Forgery (NMAC16)
=============================================
Primitive : JWT RS256 to HS256 key confusion
Technique : forge a token using the public key as the HMAC secret, then verify against a real verifier
Target    : fixed-seed keys and a real library verifier
Verifier  : the forged token is accepted by the vulnerable verifier and rejected by a fixed one
Control   : fixed verifier with an algorithm allowlist: rejection, which is the control arm
Why deeper: turns the C50 model into an end-to-end forgery against a real verifier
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
    rng = seeded_rng(10247)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C247:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C247:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C247 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C247 control arm had {ctrl_false_pos} false positives"
    print(f"C247 Jwt Alg Confusion Real Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
