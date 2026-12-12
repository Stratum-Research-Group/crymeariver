#!/usr/bin/env python3
"""
C244: Hkdf Expand Info Collision (NMAC13)
==========================================
Primitive : RFC 5869 HKDF-Expand with unframed info = ctx || role
Technique : collide derived OKM across distinct (ctx, role) pairs
Target    : fixed-seed PRKs with ambiguous (ctx, role) splits, five seeds
Verifier  : produces identical OKM for (ctx1, role1) != (ctx2, role2) on 5 of 5
Control   : length-prefixed info framing: distinct OKMs on 5 of 5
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


def _hkdf_expand_1(prk: bytes, info: bytes) -> bytes:
    return hmac.new(prk, info + b"\x01", hashlib.sha256).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10244)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        prk = bytes(rng.randrange(256) for _ in range(32))
        c1, r1 = b"tls13:", b"client_key"
        c2, r2 = b"tls13:client_", b"key"
        if (c1, r1) != (c2, r2) and _hkdf_expand_1(prk, c1 + r1) == _hkdf_expand_1(prk, c2 + r2):
            recovered += 1
        i1 = len(c1).to_bytes(2, "big") + c1 + len(r1).to_bytes(2, "big") + r1
        i2 = len(c2).to_bytes(2, "big") + c2 + len(r2).to_bytes(2, "big") + r2
        if _hkdf_expand_1(prk, i1) == _hkdf_expand_1(prk, i2):
            ctrl_false_pos += 1
    assert recovered == trials, f"C244 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C244 control had {ctrl_false_pos} false positives"
    print(f"C244 HKDF-Expand Info Collision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
