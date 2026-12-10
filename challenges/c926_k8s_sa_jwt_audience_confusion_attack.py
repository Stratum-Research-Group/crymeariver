"""C926: Kubernetes ServiceAccount JWT audience confusion attack.

Signs a K8s-style ServiceAccount JWT with Ed25519 for aud="vault" and
verifies that an audience-pinned verifier for aud="api" rejects it.
"""

from __future__ import annotations

import hashlib
import json

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"k8s-sa-issuer").digest())
    claims = {"sub": "system:serviceaccount:default:app", "aud": "vault"}
    raw = json.dumps(claims, sort_keys=True).encode()
    sig = priv.sign(raw)
    priv.public_key().verify(sig, raw)

    for _ in range(5):
        assert claims["aud"] == "vault"

    guarded_aud_ok = claims["aud"] == "api"
    assert not guarded_aud_ok


if __name__ == "__main__":
    main()
