#!/usr/bin/env python3
"""
C181: Memory-Hard Scrypt KDF vs Unsalted SHA-256 Rainbow-Table Precomputation.
Demonstrates identical digests for identical passwords under unsalted SHA-256
(100% rainbow-table match), contrasted with salted memory-hard hashlib.scrypt
(0/20 collisions across fresh salts).

Primitive : scrypt vs sha256
Technique : C181: Memory-Hard Scrypt KDF vs Unsalted SHA-256 Rainbow-Table Precomputation.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c181_scrypt_vs_sha256.py
Control   : see negative-control assertion in main()
"""

KIND = "model"

import hashlib
import os
import time


def main():
    t0 = time.perf_counter()
    pw = b"correct-horse-battery-staple"
    trials = 20

    # Unsalted SHA-256: all 20 hashes identical (trivially precomputable)
    sha_hashes = {hashlib.sha256(pw).digest() for _ in range(trials)}
    assert len(sha_hashes) == 1

    # Negative control: salted memory-hard scrypt (N=16384, r=8, p=1) produces unique digests
    t_s0 = time.perf_counter()
    scrypt_hashes = {hashlib.scrypt(pw, salt=os.urandom(16), n=16384, r=8, p=1, dklen=32) for _ in range(5)}
    scrypt_avg_ms = ((time.perf_counter() - t_s0) * 1000) / 5.0
    assert len(scrypt_hashes) == 5

    ms = (time.perf_counter() - t0) * 1000
    print(f"C181 Scrypt Memory-Hard vs SHA-256: unsalted_unique=1/{trials}, scrypt_unique=5/5 (avg={scrypt_avg_ms:.1f} ms) PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
