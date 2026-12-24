"""C560: Ed25519ph vs pure Ed25519 domain separation attack.

Uses cryptography's Ed25519PrivateKey to show that signing a raw message
under pure Ed25519 does not verify against Ed25519ph's dom2(1, ctx) || SHA512(msg).

Primitive : ed25519ph pure domain confusion attack
Technique : C560: Ed25519ph vs pure Ed25519 domain separation attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c560_ed25519ph_pure_domain_confusion_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"
SCALE = "library"


def ed25519ph_prehash(ctx: bytes, msg: bytes) -> bytes:
    dom2 = b"SigEd25519 no Ed25519 collisions\x01" + bytes([len(ctx)]) + ctx
    return dom2 + hashlib.sha512(msg).digest()


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"ed25519ph-k").digest())
    msg = b"firmware-manifest"
    sig_pure = priv.sign(msg)

    guarded_accepted = 0
    for _ in range(5):
        try:
            priv.public_key().verify(sig_pure, ed25519ph_prehash(b"", msg))
            guarded_accepted += 1
        except InvalidSignature:
            pass

    assert guarded_accepted == 0
    assert len(sig_pure) == 64


if __name__ == "__main__":
    main()
