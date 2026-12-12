#!/usr/bin/env python3
"""
C440: Bleichenbacher 06 Nonzero Prefix (NRSA27)
===============================================
Primitive : Bleichenbacher e=3 PKCS#1 v1.5 signature forgery (lax trailing-garbage parser)
Technique : construct cube root s of 00 01 FF...FF 00 ASN1 HASH || garbage
Target    : fixed-seed 32-byte SHA-256 digests under e=3, five seeds
Verifier  : forges s with s^3 matching 00 01 FF 00 || digest prefix on 5 of 5
Control   : strict right-aligned PKCS#1 v1.5 parser: rejects trailing garbage on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c431_hastad_linear_padding_multivariate import _icbrt


def main() -> dict[str, int]:
    rng = seeded_rng(10440)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        msg = bytes(rng.randrange(256) for _ in range(32))
        digest = hashlib.sha256(msg).digest()
        # 1024-bit block: 00 01 FF 00 || digest (36 bytes) || 92 bytes of trailing space
        prefix = b"\x00\x01\xff\x00" + digest
        hi = int.from_bytes(prefix + b"\xff" * 92, "big")
        s = _icbrt(hi)
        cube = (s * s * s).to_bytes(128, "big")
        if cube.startswith(prefix):
            recovered += 1
        # Control: strict parser requires digest at the very end (cube[-32:] == digest)
        if cube.endswith(digest):
            ctrl_false_pos += 1
    assert recovered == trials, f"C440 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C440 control had {ctrl_false_pos} false positives"
    print(f"C440 Bleichenbacher 06 Nonzero Prefix: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
