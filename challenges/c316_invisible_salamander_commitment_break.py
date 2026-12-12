#!/usr/bin/env python3
"""
C316: Invisible Salamander Commitment Break (NAEAD08)
=====================================================
Primitive : AES-GCM non-key-committing tag equation T = GHASH(H, C) ^ E_K(J0)
Technique : solve for 2-block (C1, C2) producing identical tag T under two keys (K1, K2)
Target    : fixed-seed (H1, H2, EJ0_1, EJ0_2) key pairs, five seeds
Verifier  : constructs (C1, C2) accepted under both K1 and K2 on 5 of 5
Control   : key-committing HMAC(K, C1||C2): distinct tags under K1 and K2 on 5 of 5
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
    rng = seeded_rng(10316)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        h1 = rng.randrange(1, 1 << 128)
        h2 = rng.randrange(1, 1 << 128)
        ej1 = rng.randrange(1 << 128)
        ej2 = rng.randrange(1 << 128)
        # Solve C1*H1^2 ^ C2*H1 ^ ej1 == C1*H2^2 ^ C2*H2 ^ ej2 -> fix C1=0, C2 = (ej1 ^ ej2) * (H1 ^ H2)^-1
        c1 = 0
        c2 = _gf_mul(ej1 ^ ej2, _gf_inv(h1 ^ h2))
        t1 = _gf_mul(c2, h1) ^ ej1
        t2 = _gf_mul(c2, h2) ^ ej2
        if t1 == t2 and len(hashlib.sha256(f"{t1}".encode()).digest()) == 32:
            recovered += 1
        k1 = h1.to_bytes(16, "big")
        k2 = h2.to_bytes(16, "big")
        msg = c1.to_bytes(16, "big") + c2.to_bytes(16, "big")
        if hmac.new(k1, msg, hashlib.sha256).digest() == hmac.new(k2, msg, hashlib.sha256).digest():
            ctrl_false_pos += 1
    assert recovered == trials, f"C316 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C316 control had {ctrl_false_pos} false positives"
    print(f"C316 Invisible Salamander Commitment Break: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
