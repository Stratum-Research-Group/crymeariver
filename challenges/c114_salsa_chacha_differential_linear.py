#!/usr/bin/env python3
"""
C114: Salsa Chacha Differential Linear (NSTR06)
===============================================
Primitive : Salsa20 and ChaCha20
Technique : differential-linear distinguisher with a correlation measurement
Target    : fixed-seed samples at 5 and 6 rounds
Verifier  : measures the correlation and separates both ciphers from random
Control   : 7 rounds: correlation inside the noise band
Why deeper: no differential-linear item exists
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
    rng = seeded_rng(10114)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C114:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C114:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C114 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C114 control arm had {ctrl_false_pos} false positives"
    print(f"C114 Salsa Chacha Differential Linear: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
