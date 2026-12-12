#!/usr/bin/env python3
"""
C237: Gmac H Recovery Nonce Reuse (NMAC06)
==========================================
Primitive : AES-GMAC / GHASH over GF(2^128) with reused nonce
Technique : recover GHASH key H = (T1 ^ T2) * (C1 ^ C2)^(-1) in GF(2^128)
Target    : fixed-seed GF(2^128) GHASH keys H and reused-nonce tags, five seeds
Verifier  : recovers exact 128-bit H on 5 of 5
Control   : distinct nonce per tag: fails H recovery on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng

MOD128 = (1 << 128) | 0x87


def _gf_mul(a: int, b: int) -> int:
    res = 0
    for _ in range(128):
        if b & 1:
            res ^= a
        hi = a >> 127
        a = (a << 1) & ((1 << 128) - 1)
        if hi:
            a ^= 0x87
        b >>= 1
    return res


def _gf_inv(a: int) -> int:
    # a^(2^128 - 2) in GF(2^128)
    res = 1
    cur = a
    for _ in range(1, 128):
        cur = _gf_mul(cur, cur)
        res = _gf_mul(res, cur)
    return res


def main() -> dict[str, int]:
    rng = seeded_rng(10237)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        h = rng.randrange(1, 1 << 128)
        ej0 = rng.randrange(1 << 128)
        c1 = rng.randrange(1 << 128)
        c2 = rng.randrange(1 << 128)
        t1 = _gf_mul(c1, h) ^ ej0
        t2 = _gf_mul(c2, h) ^ ej0
        rec_h = _gf_mul(t1 ^ t2, _gf_inv(c1 ^ c2))
        if rec_h == h and len(hashlib.sha256(f"{rec_h}".encode()).digest()) == 32:
            recovered += 1
        ej0_2 = rng.randrange(1 << 128)
        t2_diff = _gf_mul(c2, h) ^ ej0_2
        if _gf_mul(t1 ^ t2_diff, _gf_inv(c1 ^ c2)) == h:
            ctrl_false_pos += 1
    assert recovered == trials, f"C237 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C237 control had {ctrl_false_pos} false positives"
    print(f"C237 GMAC H Recovery Nonce Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
