"""C907: ML-DSA (FIPS 204) context-string stripping attack.

Models FIPS 204 domain-separated message encoding M' = 0x00 || len(ctx) || ctx || M
with Ed25519, showing that stripping ctx allows cross-context replay unless M'
binds the context string.
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"


def encode_m_prime(ctx: bytes, msg: bytes) -> bytes:
    return b"\x00" + bytes([len(ctx)]) + ctx + msg


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"mldsa-ctx").digest())
    msg = b"authorize-transfer"
    sig = priv.sign(encode_m_prime(b"prod-ctx", msg))

    guarded_rejected = False
    for _ in range(5):
        try:
            priv.public_key().verify(sig, encode_m_prime(b"", msg))
        except InvalidSignature:
            guarded_rejected = True

    assert guarded_rejected
    assert encode_m_prime(b"prod-ctx", msg) != encode_m_prime(b"", msg)


if __name__ == "__main__":
    main()
