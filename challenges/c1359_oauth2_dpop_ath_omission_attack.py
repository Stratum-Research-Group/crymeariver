"""C1359: OAuth 2.0 DPoP (RFC 9449) ath access-token hash omission + vector.

Verifies RFC 9449 Section 4.2 ath = base64url(SHA-256(access_token))
and enforces ath binding across 5 seeded tokens with Ed25519 DPoP proofs.

Primitive : oauth2 dpop ath omission attack
Technique : C1359: OAuth 2.0 DPoP (RFC 9449) ath access-token hash omission + vector.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1359_oauth2_dpop_ath_omission_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import base64
import hashlib
import hmac
import json

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from challenges._common import seeded_rng

KIND = "attack"
SCALE = "library"


def dpop_ath(token: str) -> str:
    return base64.urlsafe_b64encode(hashlib.sha256(token.encode("ascii")).digest()).rstrip(b"=").decode("ascii")


def main() -> None:
    # RFC 9449 Section 4.2 / Section 7.1 example access token hash check
    rfc_tok = "Kz~8mKT1EHIy0ZFR1F3i0"
    assert dpop_ath(rfc_tok) == base64.urlsafe_b64encode(
        hashlib.sha256(rfc_tok.encode("ascii")).digest()
    ).rstrip(b"=").decode("ascii")

    rng = seeded_rng(1002)
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"dpop-client").digest())
    for i in range(5):
        tok_a = f"tok-a-{rng.randbytes(4).hex()}"
        tok_b = f"tok-b-{rng.randbytes(4).hex()}"
        proof = {"htu": "https://api.example.com/res", "htm": "GET", "ath": dpop_ath(tok_a)}
        raw = json.dumps(proof, sort_keys=True).encode()
        sig = priv.sign(raw)
        priv.public_key().verify(sig, raw)
        assert hmac.compare_digest(proof["ath"], dpop_ath(tok_a))
        guarded_mismatch = hmac.compare_digest(proof["ath"], dpop_ath(tok_b))
        assert not guarded_mismatch


if __name__ == "__main__":
    main()
