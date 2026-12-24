#!/usr/bin/env python3
"""
C202: HMAC-SHA256 Equivalent-Key Collisions
===========================================
Demonstrates RFC 2104 HMAC key-normalization equivalences:
1. Any key K longer than the 64-byte block size is hashed to SHA-256(K), so
   HMAC(K, m) == HMAC(SHA-256(K), m) for all messages m.
2. Any key K shorter than 64 bytes is zero-padded to 64 bytes, so
   HMAC(K, m) == HMAC(K || 0x00*t, m).
- Attack: `20/20` equivalent-key pairs produce identical HMAC-SHA256 tags.
- Control: `0/20` distinct fixed-32-byte random keys collide.

Primitive : hmac equivalent keys
Technique : C202: HMAC-SHA256 Equivalent-Key Collisions
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c202_hmac_equivalent_keys.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import hmac
import os


def main():
    trials = 20
    equiv_collided = 0
    fixed32_ctrl = 0

    for i in range(trials):
        msg = f"hmac-equiv-test-{i}".encode()
        long_k = os.urandom(80)
        hashed_k = hashlib.sha256(long_k).digest()
        short_k = os.urandom(20)
        padded_k = short_k + b"\x00" * 12

        t_long = hmac.new(long_k, msg, hashlib.sha256).digest()
        t_hash = hmac.new(hashed_k, msg, hashlib.sha256).digest()
        t_short = hmac.new(short_k, msg, hashlib.sha256).digest()
        t_pad = hmac.new(padded_k, msg, hashlib.sha256).digest()

        if hmac.compare_digest(t_long, t_hash) and hmac.compare_digest(t_short, t_pad):
            equiv_collided += 1

        # Control: distinct fixed-32-byte random keys
        k1 = os.urandom(32)
        k2 = os.urandom(32)
        if hmac.compare_digest(
            hmac.new(k1, msg, hashlib.sha256).digest(),
            hmac.new(k2, msg, hashlib.sha256).digest(),
        ):
            fixed32_ctrl += 1

    print(f"c202_hmac_equivalent_keys: equiv_collided={equiv_collided}/{trials}, fixed32_ctrl={fixed32_ctrl}/{trials}")
    assert equiv_collided == trials
    assert fixed32_ctrl == 0
    return {"equiv_collided": equiv_collided, "fixed32_ctrl": fixed32_ctrl}


if __name__ == "__main__":
    main()
