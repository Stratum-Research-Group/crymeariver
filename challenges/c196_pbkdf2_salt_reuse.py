#!/usr/bin/env python3
"""
C196: Password-Hash Salt Reuse Collision vs Per-User Random Salt
================================================================
Demonstrates why reusing a fixed/global salt in PBKDF2-HMAC-SHA256 leaks
duplicate passwords across users:
- With a fixed salt, 20 users sharing the same password produce only `1/20`
  unique digests (instantly revealing password equality & enabling single-table
  batch cracking).
- Control: Per-user 128-bit random salt (`os.urandom(16)`) produces `20/20`
  distinct digests for the same password.

Primitive : pbkdf2 salt reuse
Technique : C196: Password-Hash Salt Reuse Collision vs Per-User Random Salt
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c196_pbkdf2_salt_reuse.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import os


def main():
    password = b"Summer2026!"
    users = 20
    fixed_salt = b"static-app-salt!"

    # Vulnerable: fixed salt across all users
    fixed_digests = {
        hashlib.pbkdf2_hmac("sha256", password, fixed_salt, 1000) for _ in range(users)
    }

    # Control: unique 128-bit random salt per user (0 collisions across 20 users)
    salted_digests = {
        hashlib.pbkdf2_hmac("sha256", password, os.urandom(16), 1000) for _ in range(users)
    }
    salted_ctrl_collisions = users - len(salted_digests)

    print(
        f"c196_pbkdf2_salt_reuse: fixed_salt_unique={len(fixed_digests)}/{users}, "
        f"random_salt_unique={len(salted_digests)}/{users}"
    )
    assert len(fixed_digests) == 1
    assert salted_ctrl_collisions == 0
    return {"fixed_unique": len(fixed_digests), "salted_unique": len(salted_digests), "users": users}


if __name__ == "__main__":
    main()
