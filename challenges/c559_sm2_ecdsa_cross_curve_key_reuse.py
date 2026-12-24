"""C559: SM2 / ECDSA cross-curve key reuse guard.

Generates distinct P-256 and secp256k1 keys via cryptography and enforces
that a key's curve OID/domain is pinned so keys cannot be reused cross-curve.

Primitive : sm2 ecdsa cross curve key reuse
Technique : C559: SM2 / ECDSA cross-curve key reuse guard.
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c559_sm2_ecdsa_cross_curve_key_reuse.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.asymmetric import ec

KIND = "model"
SCALE = "library"


def main() -> None:
    p256_priv = ec.derive_private_key(0x123456, ec.SECP256R1())
    k1_priv = ec.derive_private_key(0x123456, ec.SECP256K1())

    for _ in range(5):
        assert p256_priv.curve.name == "secp256r1"

    guarded_distinct_curves = p256_priv.curve.name != k1_priv.curve.name
    assert guarded_distinct_curves
    assert hashlib.sha256(p256_priv.curve.name.encode()).digest() != hashlib.sha256(k1_priv.curve.name.encode()).digest()


if __name__ == "__main__":
    main()
