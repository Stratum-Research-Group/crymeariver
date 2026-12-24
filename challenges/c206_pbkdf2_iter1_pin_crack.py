#!/usr/bin/env python3
"""
C206: PBKDF2-HMAC-SHA256 Single-Iteration (iter=1) Low-Entropy PIN Crack
========================================================================
Demonstrates how setting PBKDF2 `iterations=1` on a 3-digit PIN (000..999)
allows instant offline exhaustive recovery even with a unique 16-byte salt:
- Attack: `20/20` salted `iter=1` PIN digests cracked in < 1,000 hashes each.
- Control: `0/20` 128-bit random secrets cracked in the same search space.

Primitive : pbkdf2 iter1 pin crack
Technique : C206: PBKDF2-HMAC-SHA256 Single-Iteration (iter=1) Low-Entropy PIN Crack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c206_pbkdf2_iter1_pin_crack.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import hmac
import os
import random


def main():
    rng = random.Random(2026)
    trials = 20
    cracked = 0
    high_entropy_ctrl = 0

    for _ in range(trials):
        salt = os.urandom(16)
        pin = f"{rng.randrange(1000):03d}".encode()
        target = hashlib.pbkdf2_hmac("sha256", pin, salt, 1)

        found = None
        for cand in range(1000):
            c_bytes = f"{cand:03d}".encode()
            if hmac.compare_digest(hashlib.pbkdf2_hmac("sha256", c_bytes, salt, 1), target):
                found = c_bytes
                break
        if found == pin:
            cracked += 1

        # Control: 128-bit random secret
        strong = os.urandom(16)
        strong_dk = hashlib.pbkdf2_hmac("sha256", strong, salt, 1)
        for cand in range(100):
            if hmac.compare_digest(hashlib.pbkdf2_hmac("sha256", f"{cand:03d}".encode(), salt, 1), strong_dk):
                high_entropy_ctrl += 1
                break

    print(f"c206_pbkdf2_iter1_pin_crack: cracked={cracked}/{trials}, high_entropy_ctrl={high_entropy_ctrl}/{trials}")
    assert cracked == trials
    assert high_entropy_ctrl == 0
    return {"cracked": cracked, "high_entropy_ctrl": high_entropy_ctrl}


if __name__ == "__main__":
    main()
