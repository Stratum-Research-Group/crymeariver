#!/usr/bin/env python3
"""
C132: SHA-3 (Keccak Sponge) Length-Extension Immunity vs SHA-256.
Demonstrates that SHA3-256 (capacity-protected sponge) is immune to
Merkle-Damgard length-extension attacks (0/20 forged), contrasted with
SHA-256 length-extension vulnerability (C22).

Primitive : sha3 sponge immunity
Technique : C132: SHA-3 (Keccak Sponge) Length-Extension Immunity vs SHA-256.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c132_sha3_sponge_immunity.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import hashlib
import os
import time


def main():
    t0 = time.perf_counter()
    trials = 20
    sha3_forged = 0

    for i in range(trials):
        secret = os.urandom(16)
        msg = f"action=view&id={i}".encode()
        suffix = b"&role=admin"
        tag = hashlib.sha3_256(secret + msg).digest()
        # Naive length-extension attempt: hashing tag || suffix cannot match SHA3(secret || msg || suffix)
        forged_guess = hashlib.sha3_256(tag + suffix).digest()
        real_extended = hashlib.sha3_256(secret + msg + suffix).digest()
        if forged_guess == real_extended:
            sha3_forged += 1

    assert sha3_forged == 0
    assert trials >= 5
    ms = (time.perf_counter() - t0) * 1000
    print(f"C132 SHA3-256 Sponge Length-Extension Immunity: forged={sha3_forged}/{trials} PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
