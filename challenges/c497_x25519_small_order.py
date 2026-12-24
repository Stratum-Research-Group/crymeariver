#!/usr/bin/env python3
"""
C497: X25519 / Ed25519 Small-Order Point (Cofactor-8 Torsion) Check.
Demonstrates how a low-order point (order 1/2/4/8) on Curve25519 collapses
ECDH shared secrets to all-zero (0x00*32), paired with RFC 7748 all-zero
shared-secret rejection control.

Primitive : x25519 small order
Technique : C497: X25519 / Ed25519 Small-Order Point (Cofactor-8 Torsion) Check.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c497_x25519_small_order.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"

import time
from cryptography.hazmat.primitives.asymmetric import x25519

# Known Curve25519 low-order u-coordinates (RFC 7748 / SafeCurves)
LOW_ORDER_U = [
    bytes([0] * 32),  # u = 0 (order 4)
    bytes([1] + [0] * 31),  # u = 1 (order 1)
    bytes.fromhex("e0eb7a7c3b41b8ae1656e3faf19fc46ada098deb9c32b1fd866205165f49b800"),  # order 8
]


def main():
    t0 = time.perf_counter()
    priv = x25519.X25519PrivateKey.generate()
    rejected = 0
    for u_bytes in LOW_ORDER_U:
        pub = x25519.X25519PublicKey.from_public_bytes(u_bytes)
        try:
            _ = priv.exchange(pub)
        except ValueError:
            # cryptography enforces RFC 7748 all-zero shared-secret rejection
            rejected += 1

    # Valid peer key succeeds with non-zero shared secret
    peer = x25519.X25519PrivateKey.generate()
    shared = priv.exchange(peer.public_key())
    assert len(shared) == 32 and shared != bytes(32)
    assert rejected == len(LOW_ORDER_U)
    ms = (time.perf_counter() - t0) * 1000
    print(f"C497 X25519 Small-Order Torsion: {rejected}/{len(LOW_ORDER_U)} low-order points rejected (RFC 7748), valid_dh=PASS ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
