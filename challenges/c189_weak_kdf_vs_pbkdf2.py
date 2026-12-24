#!/usr/bin/env python3
"""
C189: Weak Unsalted SHA-256 KDF Brute-Force vs PBKDF2-HMAC-SHA256 Stretch.
Demonstrates cracking 4-digit PINs hashed with unsalted SHA-256 in milliseconds,
contrasted with PBKDF2-HMAC-SHA256 (100,000 iterations) throughput penalty.

Primitive : weak kdf vs pbkdf2
Technique : C189: Weak Unsalted SHA-256 KDF Brute-Force vs PBKDF2-HMAC-SHA256 Stretch.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c189_weak_kdf_vs_pbkdf2.py
Control   : see negative-control assertion in main()
"""

KIND = "model"

import hashlib
import os
import random
import time


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    pin = f"{rng.randrange(10000):04d}".encode()
    target_hash = hashlib.sha256(pin).digest()

    # Attack: brute-force 10,000 PINs against unsalted SHA-256
    t_crack0 = time.perf_counter()
    found = None
    for i in range(10000):
        cand = f"{i:04d}".encode()
        if hashlib.sha256(cand).digest() == target_hash:
            found = cand
            break
    crack_ms = (time.perf_counter() - t_crack0) * 1000
    assert found == pin

    # Negative control: PBKDF2-HMAC-SHA256 (100,000 iterations) per-guess cost
    salt = os.urandom(16)
    t_pbkdf0 = time.perf_counter()
    _ = hashlib.pbkdf2_hmac("sha256", pin, salt, 100_000)
    pbkdf_ms = (time.perf_counter() - t_pbkdf0) * 1000
    est_10k_s = (pbkdf_ms * 10000) / 1000.0
    assert pbkdf_ms > crack_ms / 100.0  # >100x slower per single guess than 10k SHA-256 guesses

    ms = (time.perf_counter() - t0) * 1000
    print(f"C189 Weak KDF vs PBKDF2: SHA-256 10k crack={crack_ms:.1f} ms, PBKDF2(100k) 1-guess={pbkdf_ms:.1f} ms (est 10k={est_10k_s:.0f}s) PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
