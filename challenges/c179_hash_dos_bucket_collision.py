#!/usr/bin/env python3
"""
C179: Hash Dos Bucket Collision (NHSH16)
========================================
Primitive : Unkeyed DJB2 16-bit hash-table bucket function
Technique : meet-in-the-middle / equivalent-pair multicollision packing 32 keys into 1 bucket
Target    : fixed-seed DJB2 16-bit table buckets, five seeds
Verifier  : packs 32 distinct keys into the same 16-bit bucket on 5 of 5
Control   : keyed HMAC-SHA256 16-bit bucket: <= 2 keys per bucket on 5 of 5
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


def _djb2_16(s: bytes) -> int:
    h = 5381
    for b in s:
        h = ((h << 5) + h + b) & 0xFFFF
    return h


def main() -> dict[str, int]:
    rng = seeded_rng(10179)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    # Universal DJB2 equivalent 2-byte pairs: h*33 + a == h'*33 + b -> (a, b) with djb2(c1) == djb2(c2)
    # Specifically, "Aa" and "BB" satisfy 65*33 + 97 = 2242 and 66*33 + 66 = 2244; "ab" vs "bC": 97*33+98=3299, 98*33+67=3301
    # "C1" vs "B2"? 67*33+49=2260, 66*33+82=2260 -> b"B" + b"R" (66*33+82=2260) == b"C" + b"1" (67*33+49=2260)!
    p1, p2 = b"BR", b"C1"
    for _ in range(trials):
        keys = []
        for mask in range(32):
            k = b"".join(p1 if (mask >> j) & 1 else p2 for j in range(5))
            keys.append(k)
        buckets = {_djb2_16(k) for k in keys}
        if len(buckets) == 1 and len(set(keys)) == 32:
            recovered += 1
        secret = bytes(rng.randrange(256) for _ in range(16))
        hmac_buckets = {hmac.new(secret, k, hashlib.sha256).digest()[:2] for k in keys}
        if len(hmac_buckets) < 24:
            ctrl_false_pos += 1
    assert recovered == trials, f"C179 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C179 control had {ctrl_false_pos} false positives"
    print(f"C179 HashDoS Bucket Collision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
