#!/usr/bin/env python3
"""
C506: NIST P-256 ECDH Off-Curve Public Key Point Rejection
==========================================================
Verifies that `cryptography`'s `EllipticCurvePublicKey.from_encoded_point`
validates NIST P-256 curve membership (`y^2 = x^3 - 3x + b mod p`):
- `20/20` valid uncompressed P-256 public keys (`0x04 || x || y`) are accepted.
- `20/20` off-curve points (perturbed `y + 1`) are rejected with `ValueError`.

Primitive : p256 offcurve point rejection
Technique : C506: NIST P-256 ECDH Off-Curve Public Key Point Rejection
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c506_p256_offcurve_point_rejection.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ec


def main():
    trials = 20
    valid_ok = 0
    offcurve_rejected = 0

    for _ in range(trials):
        priv = ec.generate_private_key(ec.SECP256R1())
        raw = priv.public_key().public_bytes(
            serialization.Encoding.X962,
            serialization.PublicFormat.UncompressedPoint,
        )
        ec.EllipticCurvePublicKey.from_encoded_point(ec.SECP256R1(), raw)
        valid_ok += 1

        # Perturb last byte of y-coordinate so point is off-curve
        bad = raw[:-1] + bytes([raw[-1] ^ 0x01])
        try:
            ec.EllipticCurvePublicKey.from_encoded_point(ec.SECP256R1(), bad)
        except ValueError:
            offcurve_rejected += 1

    print(
        f"c506_p256_offcurve_point_rejection: valid={valid_ok}/{trials}, "
        f"offcurve_rejected={offcurve_rejected}/{trials}"
    )
    assert valid_ok == trials
    assert offcurve_rejected == trials


if __name__ == "__main__":
    main()
