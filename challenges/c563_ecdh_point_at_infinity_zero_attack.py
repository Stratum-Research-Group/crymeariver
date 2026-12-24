"""C563: ECDH point-at-infinity / all-zero public key rejection + RFC 7748 vector.

Verifies RFC 7748 Section 6.1 X25519 key-exchange test vector and confirms
that cryptography's X25519PrivateKey.exchange() rejects the all-zero
low-order public key with ValueError.

Primitive : ecdh point at infinity zero attack
Technique : C563: ECDH point-at-infinity / all-zero public key rejection + RFC 7748 vector.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c563_ecdh_point_at_infinity_zero_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hmac

from cryptography.hazmat.primitives.asymmetric.x25519 import (
    X25519PrivateKey,
    X25519PublicKey,
)

KIND = "attack"
SCALE = "library"


def main() -> None:
    # RFC 7748 Section 6.1 test vector
    alice_priv = X25519PrivateKey.from_private_bytes(
        bytes.fromhex("77076d0a7318a57d3c16c17251b26645df4c2f87ebc0992ab177fba51db92c2a")
    )
    bob_pub = X25519PublicKey.from_public_bytes(
        bytes.fromhex("de9edb7d7b7dc1b4d35b61c2ece435373f8343c85b78674dadfc7e146f882b4f")
    )
    expected_ss = bytes.fromhex("4a5d9d5ba4ce2de1728e3bf480350f25e07e21c947d19e3376f09b3c1e161742")
    assert hmac.compare_digest(alice_priv.exchange(bob_pub), expected_ss)

    zero_pub = X25519PublicKey.from_public_bytes(b"\x00" * 32)
    guarded_zero_accepted = 0
    for _ in range(5):
        try:
            alice_priv.exchange(zero_pub)
            guarded_zero_accepted += 1
        except ValueError:
            pass

    assert guarded_zero_accepted == 0


if __name__ == "__main__":
    main()
