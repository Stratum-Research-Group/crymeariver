#!/usr/bin/env python3
"""
C205: HKDF-SHA256 RFC 5869 `salt=None` vs All-Zero Salt Equivalence
===================================================================
Per RFC 5869 Section 2.2, HKDF-Extract with `salt=None` (or `b""`) defaults
to a string of `HashLen` (32) zero bytes, so `HKDF(ikm, salt=None)` and
`HKDF(ikm, salt=b"\\x00"*32)` derive identical keys:
- Attack: `20/20` omitted-salt and all-zero-salt HKDF derivations collide.
- Control: `0/20` random-salt derivations collide with omitted-salt HKDF.

Primitive : hkdf salt zero vs empty
Technique : C205: HKDF-SHA256 RFC 5869 `salt=None` vs All-Zero Salt Equivalence
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c205_hkdf_salt_zero_vs_empty.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import hmac
import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


def hkdf_derive(ikm: bytes, salt: bytes | None) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=32, salt=salt, info=b"ctx").derive(ikm)


def main():
    trials = 20
    equiv_collided = 0
    rand_salt_ctrl = 0

    for _ in range(trials):
        ikm = os.urandom(32)
        k_none = hkdf_derive(ikm, None)
        k_zero = hkdf_derive(ikm, b"\x00" * 32)
        if hmac.compare_digest(k_none, k_zero):
            equiv_collided += 1

        k_rand = hkdf_derive(ikm, os.urandom(32))
        if hmac.compare_digest(k_none, k_rand):
            rand_salt_ctrl += 1

    print(f"c205_hkdf_salt_zero_vs_empty: equiv_collided={equiv_collided}/{trials}, rand_salt_ctrl={rand_salt_ctrl}/{trials}")
    assert equiv_collided == trials
    assert rand_salt_ctrl == 0
    return {"equiv_collided": equiv_collided, "rand_salt_ctrl": rand_salt_ctrl}


if __name__ == "__main__":
    main()
