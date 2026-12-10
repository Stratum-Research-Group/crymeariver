"""C976: Ed25519ph vs pure Ed25519 domain separation attack.

Uses cryptography's Ed25519PrivateKey to show that signing a raw message
under pure Ed25519 does not verify against Ed25519ph's dom2(1, ctx) || SHA512(msg).
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"


def ed25519ph_prehash(ctx: bytes, msg: bytes) -> bytes:
    dom2 = b"SigEd25519 no Ed25519 collisions\x01" + bytes([len(ctx)]) + ctx
    return dom2 + hashlib.sha512(msg).digest()


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"ed25519ph-k").digest())
    msg = b"firmware-manifest"
    sig_pure = priv.sign(msg)

    guarded_rejected = False
    for _ in range(5):
        try:
            priv.public_key().verify(sig_pure, ed25519ph_prehash(b"", msg))
        except InvalidSignature:
            guarded_rejected = True

    assert guarded_rejected
    assert ed25519ph_prehash(b"", msg) != msg


if __name__ == "__main__":
    main()
