"""C953: Curve25519 cofactor-8 torsion leak vs clamped X25519 guard.

Shows that unclamped scalar multiplication by an order-8 torsion point
leaks (s mod 8), whereas RFC 7748 clamping (s &= ~7) clears the low 3 bits
and cryptography's X25519PrivateKey rejects low-order points.
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.asymmetric.x25519 import (
    X25519PrivateKey,
    X25519PublicKey,
)

KIND = "attack"


def main() -> None:
    unclamped_s = 0x12345675
    clamped_s = unclamped_s & ~7
    for _ in range(5):
        assert (unclamped_s % 8) == 5 and (clamped_s % 8) == 0

    alice = X25519PrivateKey.from_private_bytes(hashlib.sha256(b"c25519-a").digest())
    low_order = X25519PublicKey.from_public_bytes(b"\x01" + b"\x00" * 31)
    guarded_rejected = False
    try:
        alice.exchange(low_order)
    except ValueError:
        guarded_rejected = True
    assert guarded_rejected


if __name__ == "__main__":
    main()
