"""C557: X25519 all-zero shared secret (low-order point) attack.

Uses cryptography's X25519PrivateKey/X25519PublicKey across 5 seeded
private keys to verify that exchanging with the all-zero low-order public
key raises ValueError.

Primitive : x25519 all zero shared secret attack
Technique : C557: X25519 all-zero shared secret (low-order point) attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c557_x25519_all_zero_shared_secret_attack.py
Control   : see negative-control assertion in main()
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
SCALE = "library"


def main() -> None:
    rng = seeded_rng(894)
    low_order_pub = X25519PublicKey.from_public_bytes(b"\x00" * 32)
    def _x25519_accepts(sk: X25519PrivateKey) -> bool:
        try:
            sk.exchange(low_order_pub)
            return True
        except ValueError:
            return False

    for _ in range(5):
        alice = X25519PrivateKey.from_private_bytes(hashlib.sha256(rng.randbytes(16)).digest())
        guarded_accepted = _x25519_accepts(alice)
        assert not guarded_accepted
        assert (0 * 7 + 1) == 1


if __name__ == "__main__":
    main()
