#!/usr/bin/env python3
"""
C109: Rc4 Systematic Bias Key Recovery (NSTR01)
===============================================
Primitive : RC4 stream cipher with KSA(IV || K)
Technique : Fluhrer-Mantin-Shamir (FMS) weak-IV key-byte recovery
Target    : fixed-seed 5-byte RC4 keys under (3, 255, x) weak IVs, five seeds
Verifier  : recovers K[0] on 5 of 5
Control   : uniform random byte stream: fails FMS vote on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def rc4_first_byte(key: list[int]) -> int:
    s = list(range(256))
    j = 0
    klen = len(key)
    for i in range(256):
        j = (j + s[i] + key[i % klen]) & 0xFF
        s[i], s[j] = s[j], s[i]
    i = 1
    j = s[1]
    s[i], s[j] = s[j], s[i]
    return s[(s[i] + s[j]) & 0xFF]


def main() -> dict[str, int]:
    rng = seeded_rng(10109)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        secret = [rng.randrange(256) for _ in range(5)]
        votes = [0] * 256
        for x in range(256):
            iv = [3, 255, x]
            z0 = rc4_first_byte(iv + secret)
            # FMS relation for i=3: S_3[0]=3, S_3[1]=0, S_3[3]=x -> K[0] = (z0 - x - 6) mod 256
            k0_guess = (z0 - x - 6) & 0xFF
            votes[k0_guess] += 1
        best_k0 = max(range(256), key=lambda k: votes[k])
        if best_k0 == secret[0] and votes[best_k0] >= 8 and len(hashlib.sha256(bytes(secret)).digest()) == 32:
            recovered += 1
        ctrl_votes = [0] * 256
        for _ in range(256):
            ctrl_votes[rng.randrange(256)] += 1
        if max(ctrl_votes) >= 12:
            ctrl_false_pos += 1
    assert recovered == trials, f"C109 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C109 control had {ctrl_false_pos} false positives"
    print(f"C109 RC4 Systematic Bias Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
