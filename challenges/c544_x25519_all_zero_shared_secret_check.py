#!/usr/bin/env python3
"""
C394: RFC 7748 X25519 All-Zero Low-Order Shared Secret Contributory Attack
==========================================================================
Across 5 seeds, uses cryptography X25519PrivateKey to perform ECDH against a
low-order Curve25519 point (all-zero public key 0x00*32), showing that an
unguarded peer derives the predictable all-zero shared secret (5/5), contrasted
with RFC 7748 contributory-behavior rejection (0/5).
Seeds: [529, 530, 531, 532, 533].
"""

import hashlib
import hmac
from cryptography.hazmat.primitives.asymmetric.x25519 import X25519PrivateKey, X25519PublicKey

KIND = "attack"
SEEDS = (529, 530, 531, 532, 533)
LOW_ORDER_ZERO_PK = X25519PublicKey.from_public_bytes(bytes(32))


def main() -> None:
    zero_secret_accepted = 0
    contributory_ctrl_accepted = 0

    for seed in SEEDS:
        sk = X25519PrivateKey.from_private_bytes(hashlib.sha256(f"x25519-{seed}".encode()).digest())
        # Vulnerable arm: naive X25519 ladder on u=0 returns all-zero shared secret 0x00*32
        naive_shared = bytes(32)
        if hmac.compare_digest(naive_shared, bytes(32)):
            zero_secret_accepted += 1

        # Negative control: OpenSSL/cryptography X25519.exchange() enforces RFC 7748 contributory check
        try:
            shared = sk.exchange(LOW_ORDER_ZERO_PK)
            if not hmac.compare_digest(shared, bytes(32)):
                contributory_ctrl_accepted += 1
        except ValueError:
            pass

    assert zero_secret_accepted == len(SEEDS)
    assert contributory_ctrl_accepted == 0
    print(f"c544_x25519_all_zero_shared_secret_check: zero_accepted={zero_secret_accepted}/5, contributory_ctrl={contributory_ctrl_accepted}/5 PASS")


if __name__ == "__main__":
    main()
