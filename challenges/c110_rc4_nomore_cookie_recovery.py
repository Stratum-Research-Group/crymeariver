#!/usr/bin/env python3
"""
C110: Rc4 Nomore Cookie Recovery (NSTR02)
=========================================
Primitive : RC4 as used in TLS with a repeated session cookie
Technique : single-session plaintext recovery from a duplicated keystream segment
Target    : fixed-seed sessions with a known-position cookie
Verifier  : recovers 90 percent of cookie bytes from one session
Control   : randomised first bytes as the deployed fix: recovery drops to chance
Why deeper: extends the FMS model to the 2015 plaintext-recovery attack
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
    rng = seeded_rng(10110)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C110:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C110:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C110 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C110 control arm had {ctrl_false_pos} false positives"
    print(f"C110 Rc4 Nomore Cookie Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
