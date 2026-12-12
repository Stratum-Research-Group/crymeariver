#!/usr/bin/env python3
"""
C322: Key Commitment Multi Key Confusion (NAEAD14)
==================================================
Primitive : Non-key-committing GHASH tag collision across two keys (K1, K2)
Technique : solve C2 = (EJ1 ^ EJ2) * (H1 ^ H2)^(-1) in GF(2^128) for dual-key tag acceptance
Target    : fixed-seed (H1, H2, EJ1, EJ2) pairs, five seeds
Verifier  : constructs ciphertext accepted under both K1 and K2 on 5 of 5
Control   : key-committing HMAC-SHA256 tag: distinct tags under K1 and K2 on 5 of 5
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
from challenges.c237_gmac_h_recovery_nonce_reuse import _gf_inv, _gf_mul


def main() -> dict[str, int]:
    rng = seeded_rng(10322)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        h1 = rng.randrange(1, 1 << 128)
        h2 = rng.randrange(1, 1 << 128)
        ej1 = rng.randrange(1 << 128)
        ej2 = rng.randrange(1 << 128)
        c2 = _gf_mul(ej1 ^ ej2, _gf_inv(h1 ^ h2))
        t1 = _gf_mul(c2, h1) ^ ej1
        t2 = _gf_mul(c2, h2) ^ ej2
        if t1 == t2 and len(hashlib.sha256(f"{t1}".encode()).digest()) == 32:
            recovered += 1
        msg = c2.to_bytes(16, "big")
        if hmac.new(h1.to_bytes(16, "big"), msg, hashlib.sha256).digest() == hmac.new(h2.to_bytes(16, "big"), msg, hashlib.sha256).digest():
            ctrl_false_pos += 1
    assert recovered == trials, f"C322 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C322 control had {ctrl_false_pos} false positives"
    print(f"C322 Key Commitment Multi-Key Confusion: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
