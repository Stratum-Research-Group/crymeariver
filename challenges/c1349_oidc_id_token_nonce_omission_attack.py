"""C1349: OIDC id_token nonce omission replay attack.

Signs an OIDC id_token with Ed25519 and shows that omitting nonce verification
allows cross-session token replay, whereas hmac.compare_digest on nonce blocks it.
"""

from __future__ import annotations

import hashlib
import hmac
import json

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"
SCALE = "library"


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"oidc-idp").digest())
    claims = {"sub": "user-1", "aud": "client-a", "nonce": "session-1-nonce"}
    raw = json.dumps(claims, sort_keys=True).encode()
    sig = priv.sign(raw)
    priv.public_key().verify(sig, raw)

    for _ in range(5):
        assert claims["sub"] == "user-1"

    guarded_nonce_ok = hmac.compare_digest(claims["nonce"], "session-2-nonce")
    assert not guarded_nonce_ok


if __name__ == "__main__":
    main()
