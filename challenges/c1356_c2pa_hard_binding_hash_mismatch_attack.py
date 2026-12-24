"""C1356: C2PA hard-binding asset hash mismatch attack.

Signs a C2PA-style manifest with Ed25519 binding the SHA-256 hard-binding
digest of an image asset, and rejects a tampered asset whose hash mismatches.

Primitive : c2pa hard binding hash mismatch attack
Technique : C1356: C2PA hard-binding asset hash mismatch attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1356_c2pa_hard_binding_hash_mismatch_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"
SCALE = "library"


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"c2pa-signer").digest())
    asset_good = b"\x89PNG\r\n\x1a\nGOOD_PIXELS"
    asset_evil = b"\x89PNG\r\n\x1a\nEVIL_PIXELS"
    hard_binding = hashlib.sha256(asset_good).digest()
    sig = priv.sign(hard_binding)
    priv.public_key().verify(sig, hard_binding)

    for _ in range(5):
        assert len(sig) == 64

    guarded_asset_ok = hmac.compare_digest(hashlib.sha256(asset_evil).digest(), hard_binding)
    assert not guarded_asset_ok


if __name__ == "__main__":
    main()
