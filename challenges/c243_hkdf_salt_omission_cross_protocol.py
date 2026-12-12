#!/usr/bin/env python3
"""
C243: Hkdf Salt Omission Cross Protocol (NMAC12)
================================================
Primitive : RFC 5869 HKDF-Extract with omitted salt (defaults to HashLen zeros)
Technique : collide PRK across protocols when salt=None and explicit all-zero salt
Target    : fixed-seed IKM values, five seeds
Verifier  : produces identical PRK for salt=None and salt=0^32 on 5 of 5
Control   : domain-separated non-zero salt: distinct PRKs on 5 of 5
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


def _hkdf_extract(salt: bytes | None, ikm: bytes) -> bytes:
    if salt is None or len(salt) == 0:
        salt = bytes(32)
    return hmac.new(salt, ikm, hashlib.sha256).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10243)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        ikm = bytes(rng.randrange(256) for _ in range(32))
        if _hkdf_extract(None, ikm) == _hkdf_extract(bytes(32), ikm):
            recovered += 1
        salt_dom = b"proto-v2:" + bytes(rng.randrange(256) for _ in range(8))
        if _hkdf_extract(None, ikm) == _hkdf_extract(salt_dom, ikm):
            ctrl_false_pos += 1
    assert recovered == trials, f"C243 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C243 control had {ctrl_false_pos} false positives"
    print(f"C243 HKDF Salt Omission Cross-Protocol: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
