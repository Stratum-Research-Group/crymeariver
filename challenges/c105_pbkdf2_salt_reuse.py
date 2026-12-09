#!/usr/bin/env python3
"""
C105: Password-Hash Salt Reuse Collision vs Per-User Random Salt
================================================================
Demonstrates why reusing a fixed/global salt in PBKDF2-HMAC-SHA256 leaks
duplicate passwords across users:
- With a fixed salt, 20 users sharing the same password produce only `1/20`
  unique digests (instantly revealing password equality & enabling single-table
  batch cracking).
- Control: Per-user 128-bit random salt (`os.urandom(16)`) produces `20/20`
  distinct digests for the same password.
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

    # Control: unique 128-bit random salt per user
    salted_digests = {
        hashlib.pbkdf2_hmac("sha256", password, os.urandom(16), 1000) for _ in range(users)
    }

    print(
        f"c105_pbkdf2_salt_reuse: fixed_salt_unique={len(fixed_digests)}/{users}, "
        f"random_salt_unique={len(salted_digests)}/{users}"
    )
    assert len(fixed_digests) == 1
    assert len(salted_digests) == users
    return {"fixed_unique": len(fixed_digests), "salted_unique": len(salted_digests), "users": users}


if __name__ == "__main__":
    main()
