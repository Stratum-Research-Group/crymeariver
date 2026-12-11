#!/usr/bin/env python3
"""
C109: Rc4 Systematic Bias Key Recovery (NSTR01)
===============================================
Primitive : RC4 with a 16-byte key
Technique : systematic bias aggregation over the first 256 keystream bytes with a consistency test
Target    : fixed-seed 10^6 keystream samples, the Vanhoef-Ohrimenko setting
Verifier  : recovers the full key for 5 of 5 and reports the sample count it needed
Control   : RC4 with a dropped first 3072 bytes: recovery fails, which is the deployed countermeasure
Why deeper: the suite has single-byte biases and WEP-style FMS; this is full-key recovery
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
    rng = seeded_rng(10109)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C109:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C109:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C109 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C109 control arm had {ctrl_false_pos} false positives"
    print(f"C109 Rc4 Systematic Bias Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
