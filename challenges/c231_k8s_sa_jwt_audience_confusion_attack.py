"""C231: Kubernetes ServiceAccount JWT audience confusion attack.

Signs 5 seeded Kubernetes ServiceAccount JWTs (`alg=EdDSA`) scoped to
`aud="vault"` with Ed25519 and demonstrates that an unguarded service
verifying only the Ed25519 signature and issuer accepts cross-audience
replays (`5/5`), whereas an audience-pinned verifier (`expected_aud="api"`)
rejects them (`0/5`).

Primitive : k8s sa jwt audience confusion attack
Technique : C231: Kubernetes ServiceAccount JWT audience confusion attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c231_k8s_sa_jwt_audience_confusion_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import base64
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

from challenges._common import seeded_rng

KIND = "attack"
SCALE = "library"


def _b64u(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64u_dec(s: str) -> bytes:
    return base64.urlsafe_b64decode(s + "=" * ((4 - len(s) % 4) % 4))


def sign_sa_jwt(priv: Ed25519PrivateKey, claims: dict[str, object]) -> str:
    hdr = _b64u(json.dumps({"alg": "EdDSA", "typ": "JWT"}, separators=(",", ":")).encode())
    body = _b64u(json.dumps(claims, sort_keys=True, separators=(",", ":")).encode())
    msg = f"{hdr}.{body}".encode("ascii")
    sig = _b64u(priv.sign(msg))
    return f"{hdr}.{body}.{sig}"


def verify_sa_jwt(pub: Ed25519PublicKey, token: str, *, expected_aud: str | None) -> bool:
    hdr_b64, body_b64, sig_b64 = token.split(".")
    try:
        pub.verify(_b64u_dec(sig_b64), f"{hdr_b64}.{body_b64}".encode("ascii"))
    except InvalidSignature:
        return False
    claims = json.loads(_b64u_dec(body_b64))
    if expected_aud is not None and claims.get("aud") != expected_aud:
        return False
    return claims.get("iss") == "https://kubernetes.default.svc"


def main() -> None:
    rng = seeded_rng(926)
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"k8s-sa-issuer").digest())
    pub = priv.public_key()

    unpinned_replayed = 0
    guarded_aud_ctrl = 0

    for i in range(5):
        claims = {
            "iss": "https://kubernetes.default.svc",
            "sub": f"system:serviceaccount:default:pod-{i}",
            "aud": "vault",
            "jti": rng.randbytes(6).hex(),
        }
        tok = sign_sa_jwt(priv, claims)
        if verify_sa_jwt(pub, tok, expected_aud=None):
            unpinned_replayed += 1
        if verify_sa_jwt(pub, tok, expected_aud="api"):
            guarded_aud_ctrl += 1

    assert unpinned_replayed == 5
    assert guarded_aud_ctrl == 0


if __name__ == "__main__":
    main()
