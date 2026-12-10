"""C1046: ECDH point-at-infinity / all-zero public key rejection.

Verifies that cryptography's X25519PrivateKey.exchange() rejects the
all-zero low-order public key with ValueError, preventing forced-zero secrets.
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.asymmetric.x25519 import (
    X25519PrivateKey,
    X25519PublicKey,
)

KIND = "attack"


def main() -> None:
    priv = X25519PrivateKey.from_private_bytes(hashlib.sha256(b"ecdh-inf").digest())
    zero_pub = X25519PublicKey.from_public_bytes(b"\x00" * 32)
    guarded_rejected = False
    for _ in range(5):
        try:
            priv.exchange(zero_pub)
        except ValueError:
            guarded_rejected = True

    assert guarded_rejected
    assert len(priv.public_key().public_bytes_raw()) == 32


if __name__ == "__main__":
    main()
