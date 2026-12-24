#!/usr/bin/env python3
"""
C203: PBKDF2-HMAC-SHA256 Long-Password Equivalence Collision
============================================================
Because PBKDF2-HMAC-SHA256 uses HMAC-SHA256 as its PRF, any password P longer
than the 64-byte SHA-256 block size is pre-hashed to SHA-256(P), causing
PBKDF2(P, salt) == PBKDF2(SHA-256(P), salt) for identical salt and iterations:
- Attack: `20/20` long passwords collide identically with their 32-byte SHA-256
  digest under PBKDF2-HMAC-SHA256.
- Control: `0/20` distinct normal passwords collide.

Primitive : pbkdf2 hmac key wrap equiv
Technique : C203: PBKDF2-HMAC-SHA256 Long-Password Equivalence Collision
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c203_pbkdf2_hmac_key_wrap_equiv.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import hmac
import os


def main():
    trials = 20
    collided = 0
    distinct_ctrl = 0

    for _ in range(trials):
        salt = os.urandom(16)
        long_pw = os.urandom(80)
        digest_pw = hashlib.sha256(long_pw).digest()

        dk1 = hashlib.pbkdf2_hmac("sha256", long_pw, salt, 1000)
        dk2 = hashlib.pbkdf2_hmac("sha256", digest_pw, salt, 1000)
        if hmac.compare_digest(dk1, dk2):
            collided += 1

        # Control: distinct passwords do not collide
        other_pw = os.urandom(32)
        dk_other = hashlib.pbkdf2_hmac("sha256", other_pw, salt, 1000)
        if hmac.compare_digest(dk1, dk_other):
            distinct_ctrl += 1

    print(f"c203_pbkdf2_hmac_key_wrap_equiv: collided={collided}/{trials}, distinct_pw_ctrl={distinct_ctrl}/{trials}")
    assert collided == trials
    assert distinct_ctrl == 0
    return {"collided": collided, "distinct_ctrl": distinct_ctrl}


if __name__ == "__main__":
    main()
