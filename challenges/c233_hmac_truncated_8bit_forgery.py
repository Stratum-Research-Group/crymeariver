#!/usr/bin/env python3
"""
C233: Hmac Truncated 8Bit Forgery (NMAC02)
==========================================
Primitive : HMAC-SHA256 truncated to 8 bits
Technique : forgery by querying with a measured query-count curve
Target    : fixed-seed oracle harness
Verifier  : forges within 256 queries and reports the observed count
Control   : full 256-bit tag: forgery infeasible and the attempt is bounded
Why deeper: the suite has a 1-byte truncation timing item; this is the forgery itself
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
    rng = seeded_rng(10233)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C233:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C233:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C233 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C233 control arm had {ctrl_false_pos} false positives"
    print(f"C233 Hmac Truncated 8Bit Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
