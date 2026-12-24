#!/usr/bin/env python3
"""
C125: Birthday Collision Attack on Truncated Hash (32-bit SHA-256 Prefix).
Demonstrates finding a genuine collision on 32-bit truncated SHA-256 in
~sqrt(2^32) = 2^16 evaluations via birthday paradox, contrasted with full
256-bit SHA-256 collision resistance (0 collisions).

Primitive : birthday collision
Technique : C125: Birthday Collision Attack on Truncated Hash (32-bit SHA-256 Prefix).
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c125_birthday_collision.py
Control   : see negative-control assertion in main()
"""

KIND = "model"

import hashlib
import time


def main():
    t0 = time.perf_counter()
    seen_32: dict[bytes, int] = {}
    seen_256: set[bytes] = set()
    coll_32 = False
    coll_256 = False
    iters = 0

    for i in range(250000):
        iters = i + 1
        h = hashlib.sha256(f"bday-{i}".encode()).digest()
        if h in seen_256:
            coll_256 = True
        seen_256.add(h)
        p32 = h[:4]
        if p32 in seen_32:
            j = seen_32[p32]
            assert i != j
            assert hashlib.sha256(f"bday-{i}".encode()).digest()[:4] == hashlib.sha256(f"bday-{j}".encode()).digest()[:4]
            coll_32 = True
            break
        seen_32[p32] = i

    assert coll_32 and not coll_256
    ms = (time.perf_counter() - t0) * 1000
    print(f"C125 Birthday Collision (32-bit SHA-256): collision found in {iters} hashes PASS, full_256_ctrl=0 ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
