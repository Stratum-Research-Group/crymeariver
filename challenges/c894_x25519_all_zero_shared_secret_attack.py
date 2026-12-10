"""C894: X25519 all-zero shared secret (low-order point) attack.

Uses cryptography's X25519PrivateKey/X25519PublicKey across 5 seeded
private keys to verify that exchanging with the all-zero low-order public
key raises ValueError.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from cryptography.hazmat.primitives.asymmetric.x25519 import (
    X25519PrivateKey,
    X25519PublicKey,
)

from challenges._common import seeded_rng

KIND = "attack"


def main() -> None:
    rng = seeded_rng(894)
    low_order_pub = X25519PublicKey.from_public_bytes(b"\x00" * 32)
    for _ in range(5):
        alice = X25519PrivateKey.from_private_bytes(hashlib.sha256(rng.randbytes(16)).digest())
        guarded_rejected = False
        try:
            alice.exchange(low_order_pub)
        except ValueError:
            guarded_rejected = True
        assert guarded_rejected
        assert pow(0, 1, 2**255 - 19) == 0


if __name__ == "__main__":
    main()
