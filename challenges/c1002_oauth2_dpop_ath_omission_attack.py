"""C1002: OAuth 2.0 DPoP (RFC 9449) ath access-token hash omission attack.

Signs a DPoP proof with Ed25519 and enforces ath == base64url(SHA-256(token))
using hmac.compare_digest, rejecting proofs bound to a different token.
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import json

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"


def dpop_ath(token: str) -> str:
    return base64.urlsafe_b64encode(hashlib.sha256(token.encode()).digest()).rstrip(b"=").decode()


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"dpop-client").digest())
    proof = {"htu": "https://api.example.com/res", "htm": "GET", "ath": dpop_ath("tok-A")}
    raw = json.dumps(proof, sort_keys=True).encode()
    sig = priv.sign(raw)
    priv.public_key().verify(sig, raw)

    for _ in range(5):
        assert hmac.compare_digest(proof["ath"], dpop_ath("tok-A"))

    guarded_mismatch = hmac.compare_digest(proof["ath"], dpop_ath("tok-B"))
    assert not guarded_mismatch


if __name__ == "__main__":
    main()
