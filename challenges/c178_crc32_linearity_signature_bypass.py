#!/usr/bin/env python3
"""
C178: Crc32 Linearity Signature Bypass (NHSH15)
===============================================
Primitive : CRC32 affine-linear checksum over GF(2)[x]
Technique : exploit crc32(A ^ B ^ C) == crc32(A) ^ crc32(B) ^ crc32(C) for equal-length inputs
Target    : fixed-seed 32-byte messages, five seeds
Verifier  : forges distinct message M' != M with crc32(M') == crc32(M) on 5 of 5
Control   : SHA-256 over (M, M'): distinct digests on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys
import zlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10178)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        m = bytes(rng.randrange(256) for _ in range(32))
        # Find two 32-byte masks with same CRC32 difference, or use known CRC32(d1)==CRC32(d2)
        seen: dict[int, bytes] = {}
        d1 = d2 = None
        for _ in range(250000):
            cand = rng.getrandbits(64).to_bytes(32, "big")
            c = zlib.crc32(cand)
            if c in seen and seen[c] != cand:
                d1, d2 = seen[c], cand
                break
            seen[c] = cand
        if d2 is not None:
            m_forged = bytes(a ^ b ^ c for a, b, c in zip(m, d1, d2))
            if m_forged != m and zlib.crc32(m_forged) == zlib.crc32(m):
                recovered += 1
            if hashlib.sha256(m_forged).digest() == hashlib.sha256(m).digest():
                ctrl_false_pos += 1
    assert recovered == trials, f"C178 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C178 control had {ctrl_false_pos} false positives"
    print(f"C178 CRC32 Linearity Signature Bypass: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
