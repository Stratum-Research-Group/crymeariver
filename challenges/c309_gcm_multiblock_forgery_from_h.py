#!/usr/bin/env python3
"""
C309: Gcm Multiblock Forgery From H (NAEAD01)
=============================================
Primitive : AES-GCM GHASH over GF(2^128) with known H
Technique : multi-block ciphertext malleability C1' = C1 ^ d, C2' = C2 ^ (d * H^-1) preserving GHASH
Target    : fixed-seed 2-block AES-GCM ciphertexts with known H, five seeds
Verifier  : forges distinct 2-block ciphertext with identical GHASH tag on 5 of 5
Control   : uncompensated 1-block modification: GHASH tag mismatches on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c237_gmac_h_recovery_nonce_reuse import _gf_mul


def _ghash2(c1: int, c2: int, h: int) -> int:
    return _gf_mul(_gf_mul(c1, h) ^ c2, h)


def main() -> dict[str, int]:
    rng = seeded_rng(10309)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        h = rng.randrange(1, 1 << 128)
        ej0 = rng.randrange(1 << 128)
        c1 = rng.randrange(1 << 128)
        c2 = rng.randrange(1 << 128)
        tag = _ghash2(c1, c2, h) ^ ej0
        delta = rng.randrange(1, 1 << 128)
        # Compensate c1' = c1 ^ delta with c2' = c2 ^ (delta * h) -> (c1'*h ^ c2') == (c1*h ^ c2)
        c1_f = c1 ^ delta
        c2_f = c2 ^ _gf_mul(delta, h)
        tag_f = _ghash2(c1_f, c2_f, h) ^ ej0
        if tag_f == tag and (c1_f, c2_f) != (c1, c2) and len(hashlib.sha256(f"{tag_f}".encode()).digest()) == 32:
            recovered += 1
        # Control: uncompensated modification changes GHASH tag
        if (_ghash2(c1_f, c2, h) ^ ej0) == tag:
            ctrl_false_pos += 1
    assert recovered == trials, f"C309 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C309 control had {ctrl_false_pos} false positives"
    print(f"C309 GCM Multiblock Forgery From H: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
