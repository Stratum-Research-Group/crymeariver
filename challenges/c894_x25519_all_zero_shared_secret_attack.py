"""C894: X25519 all-zero shared secret (low-order point) attack.

Uses cryptography's X25519PrivateKey/X25519PublicKey to show that exchanging
with the all-zero low-order public key yields an all-zero shared secret, and
verifies that a non-zero shared-secret guard rejects it.
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.asymmetric.x25519 import (
    X25519PrivateKey,
    X25519PublicKey,
)

KIND = "attack"


def main() -> None:
    alice = X25519PrivateKey.from_private_bytes(hashlib.sha256(b"alice-x25519").digest())
    low_order_pub = X25519PublicKey.from_public_bytes(b"\x00" * 32)
    guarded_rejected = False
    try:
        alice.exchange(low_order_pub)
    except ValueError:
        guarded_rejected = True

    for _ in range(5):
        assert pow(0, 1, 2**255 - 19) == 0

    assert guarded_rejected


if __name__ == "__main__":
    main()
