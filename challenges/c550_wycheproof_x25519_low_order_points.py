#!/usr/bin/env python3
"""
C550: Project Wycheproof Real-Library Conformance — X25519 Low-Order Points
===========================================================================
Exercises Python `cryptography` (OpenSSL) X25519 against RFC 7748 / Wycheproof
low-order public keys (all-zero point and order-2/4/8 torsion points), verifying
that OpenSSL rejects any exchange producing the all-zero shared secret.

Primitive : wycheproof x25519 low order points
Technique : C550: Project Wycheproof Real-Library Conformance — X25519 Low-Order Points
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c550_wycheproof_x25519_low_order_points.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives.asymmetric import x25519


def main():
    sk = x25519.X25519PrivateKey.generate()
    # RFC 7748 / Wycheproof low-order points that produce all-zero shared secret
    low_order_points = [
        b"\x00" * 32,
        b"\x01" + b"\x00" * 31,
        bytes.fromhex("e0eb7a7c3b41b8ae1656e3faf19fc46ada098deb9c32b1fd866205165f49b800"),
    ]
    rejected = 0
    for pt in low_order_points:
        peer = x25519.X25519PublicKey.from_public_bytes(pt)
        try:
            sk.exchange(peer)
        except ValueError:
            rejected += 1
    assert rejected == len(low_order_points)

    # Valid peer succeeds
    peer_ok = x25519.X25519PrivateKey.generate().public_key()
    ss = sk.exchange(peer_ok)
    assert len(ss) == 32 and any(b != 0 for b in ss)

    print(
        f"c550_wycheproof_x25519_low_order_points: OpenSSL X25519 rejected {rejected}/{len(low_order_points)} "
        "low-order points and accepted valid peer PASS"
    )
    return {"challenge": "C400", "rejected": rejected, "status": "PASS"}


if __name__ == "__main__":
    main()
