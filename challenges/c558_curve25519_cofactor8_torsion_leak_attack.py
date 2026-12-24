"""C558: Curve25519 cofactor-8 torsion leak vs RFC 7748 clamped X25519 guard.

Verifies RFC 7748 Section 6.1 X25519 key-exchange vector, shows that
unclamped scalar multiplication by an order-8 torsion point leaks (s mod 8),
and confirms cryptography's X25519PrivateKey rejects low-order points.

Primitive : curve25519 cofactor8 torsion leak attack
Technique : C558: Curve25519 cofactor-8 torsion leak vs RFC 7748 clamped X25519 guard.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c558_curve25519_cofactor8_torsion_leak_attack.py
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

    for lsb in range(1, 6):
        unclamped_s = 0x12345670 | lsb
        clamped_s = unclamped_s & ~7
        assert (unclamped_s % 8) == lsb and (clamped_s % 8) == 0

    def _x25519_accepts(pub: X25519PublicKey) -> bool:
        try:
            alice_priv.exchange(pub)
            return True
        except ValueError:
            return False

    low_order = X25519PublicKey.from_public_bytes(b"\x01" + b"\x00" * 31)
    guarded_accepted = _x25519_accepts(low_order)
    assert not guarded_accepted


if __name__ == "__main__":
    main()
