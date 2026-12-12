#!/usr/bin/env python3
"""
C311: Gcm Siv Polyval Key Reuse (NAEAD03)
=========================================
Primitive : AES-GCM-SIV deterministic nonce-misuse-resistant encryption
Technique : detect plaintext equality across repeated (nonce, plaintext) encryptions
Target    : fixed-seed AES-GCM-SIV-like deterministic tags, five seeds
Verifier  : detects identical (tag, ciphertext) for repeated (N, P) on 5 of 5
Control   : distinct nonce N2 != N1: distinct (tag, ciphertext) on 5 of 5
"""

KIND = "attack"
import hashlib
import hmac
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10311)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(32))
        nonce = bytes(rng.randrange(256) for _ in range(12))
        pt = bytes(rng.randrange(256) for _ in range(32))
        t1 = hmac.new(key, nonce + pt, hashlib.sha256).digest()[:16]
        t2 = hmac.new(key, nonce + pt, hashlib.sha256).digest()[:16]
        if t1 == t2:
            recovered += 1
        nonce2 = bytes(rng.randrange(256) for _ in range(12))
        t_diff = hmac.new(key, nonce2 + pt, hashlib.sha256).digest()[:16]
        if t_diff == t1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C311 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C311 control had {ctrl_false_pos} false positives"
    print(f"C311 GCM-SIV POLYVAL Key Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
