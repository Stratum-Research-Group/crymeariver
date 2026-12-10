"""C907: ML-DSA (FIPS 204) context-string stripping attack.

Uses dilithium_py.ml_dsa.ML_DSA_44 when installed (or Ed25519 domain-separated
M' = 0x00 || len(ctx) || ctx || M fallback) to show that stripping ctx
breaks signature verification.
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"


def encode_m_prime(ctx: bytes, msg: bytes) -> bytes:
    return b"\x00" + bytes([len(ctx)]) + ctx + msg


def main() -> None:
    msg = b"authorize-transfer"
    try:
        from dilithium_py.ml_dsa import ML_DSA_44  # type: ignore[import-not-found]

        pk, sk = ML_DSA_44.keygen()
        sig = ML_DSA_44.sign(sk, msg, ctx=b"prod-ctx")
        assert ML_DSA_44.verify(pk, msg, sig, ctx=b"prod-ctx")
        for _ in range(5):
            assert not ML_DSA_44.verify(pk, msg, sig, ctx=b"")
    except ModuleNotFoundError:
        priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"mldsa-ctx").digest())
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
