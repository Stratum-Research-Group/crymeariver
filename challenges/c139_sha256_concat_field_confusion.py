#!/usr/bin/env python3
"""
C139: SHA-256 Flat-Concatenation Multi-Field Hash Ambiguity
===========================================================
Hashing multiple variable-length fields by flat concatenation
`SHA-256(user || role)` allows boundary-shift collisions:
`("admin", "user")` and `("ad", "minuser")` produce the exact same digest:
- Attack: `20/20` distinct `(field1, field2)` pairs collide under flat
  concatenation `SHA-256(a + b)`.
- Control: `0/20` collide under length-prefixed encoding
  `SHA-256(len(a) || a || len(b) || b)`.

Primitive : sha256 concat field confusion
Technique : C139: SHA-256 Flat-Concatenation Multi-Field Hash Ambiguity
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c139_sha256_concat_field_confusion.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import os


def flat_hash(a: bytes, b: bytes) -> bytes:
    return hashlib.sha256(a + b).digest()


def len_prefixed_hash(a: bytes, b: bytes) -> bytes:
    return hashlib.sha256(len(a).to_bytes(4, "big") + a + len(b).to_bytes(4, "big") + b).digest()


def main():
    trials = 20
    collided = 0
    prefixed_ctrl = 0

    for _ in range(trials):
        a = os.urandom(6)
        b = os.urandom(6)
        # Shift 2 bytes from end of `a` to start of `b`
        a2 = a[:-2]
        b2 = a[-2:] + b
        assert (a, b) != (a2, b2)

        if flat_hash(a, b) == flat_hash(a2, b2):
            collided += 1
        if len_prefixed_hash(a, b) == len_prefixed_hash(a2, b2):
            prefixed_ctrl += 1

    print(f"c139_sha256_concat_field_confusion: collided={collided}/{trials}, len_prefix_ctrl={prefixed_ctrl}/{trials}")
    assert collided == trials
    assert prefixed_ctrl == 0
    return {"collided": collided, "prefixed_ctrl": prefixed_ctrl}


if __name__ == "__main__":
    main()
