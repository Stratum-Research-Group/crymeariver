#!/usr/bin/env python3
"""
C180: Multicollision Concatenated Hash (NHSH17)
===============================================
Primitive : Joux's 2^k multicollision on iterated 16-bit Merkle-Damgard hash
Technique : chain 4 sequential 16-bit block collisions to produce 16 colliding messages
Target    : fixed-seed IVs, five seeds
Verifier  : produces 16 distinct messages with identical final 16-bit hash on 5 of 5
Control   : full 256-bit SHA-256 over the same 16 messages: 16 distinct digests on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _comp16(iv: bytes, blk: bytes) -> bytes:
    return hashlib.sha256(iv + blk).digest()[:2]


def main() -> dict[str, int]:
    rng = seeded_rng(10180)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        iv = bytes(rng.randrange(256) for _ in range(2))
        pairs = []
        cur = iv
        for _step in range(4):
            seen: dict[bytes, bytes] = {}
            for i in range(1000):
                b = i.to_bytes(4, "big")
                h = _comp16(cur, b)
                if h in seen:
                    pairs.append((seen[h], b))
                    cur = h
                    break
                seen[h] = b
        msgs = []
        for mask in range(16):
            m = b"".join(pairs[j][(mask >> j) & 1] for j in range(4))
            msgs.append(m)
        final_hashes = set()
        for m in msgs:
            h = iv
            for j in range(0, len(m), 4):
                h = _comp16(h, m[j : j + 4])
            final_hashes.add(h)
        if len(final_hashes) == 1 and len(set(msgs)) == 16:
            recovered += 1
        full_hashes = {hashlib.sha256(iv + m).digest() for m in msgs}
        if len(full_hashes) != 16:
            ctrl_false_pos += 1
    assert recovered == trials, f"C180 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C180 control had {ctrl_false_pos} false positives"
    print(f"C180 Multicollision Concatenated Hash: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
