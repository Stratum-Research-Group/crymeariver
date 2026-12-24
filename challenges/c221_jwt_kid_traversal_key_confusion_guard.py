"""C221: JWT kid allowlist and asymmetric EdDSA verification (no HS256 confusion).

Verifies a JWT-like compact token signed with Ed25519, pinning alg=EdDSA and
validating kid against an explicit allowlist to prevent path-traversal kid
injection and alg-confusion attacks.

Primitive : jwt kid traversal key confusion guard
Technique : C221: JWT kid allowlist and asymmetric EdDSA verification (no HS256 confusion).
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c221_jwt_kid_traversal_key_confusion_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import base64
import hashlib
import json

from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.asymmetric.ed25519 import (
    Ed25519PrivateKey,
    Ed25519PublicKey,
)

KIND = "model"
SCALE = "library"


def _b64u(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64u_dec(text: str) -> bytes:
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def sign_jwt_eddsa(priv: Ed25519PrivateKey, kid: str, payload: dict[str, object]) -> str:
    hdr = _b64u(json.dumps({"alg": "EdDSA", "kid": kid}, separators=(",", ":")).encode())
    body = _b64u(json.dumps(payload, separators=(",", ":")).encode())
    signing_input = f"{hdr}.{body}".encode("ascii")
    sig = _b64u(priv.sign(signing_input))
    return f"{hdr}.{body}.{sig}"


def verify_jwt_eddsa(token: str, keyring: dict[str, Ed25519PublicKey]) -> dict[str, object] | None:
    parts = token.split(".")
    if len(parts) != 3:
        return None
    try:
        hdr = json.loads(_b64u_dec(parts[0]))
        if hdr.get("alg") != "EdDSA":
            return None
        kid = hdr.get("kid")
        if not isinstance(kid, str) or "/" in kid or ".." in kid or kid not in keyring:
            return None
        sig = _b64u_dec(parts[2])
        keyring[kid].verify(sig, f"{parts[0]}.{parts[1]}".encode("ascii"))
        return json.loads(_b64u_dec(parts[1]))
    except (ValueError, InvalidSignature):
        return None


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"jwt-k1").digest())
    keyring = {"key-2026": priv.public_key()}
    tok = sign_jwt_eddsa(priv, "key-2026", {"sub": "alice", "role": "user"})
    claims = verify_jwt_eddsa(tok, keyring)
    assert claims is not None and claims["sub"] == "alice"

    # Negative controls: path-traversal kid and tampered payload
    bad_kid = sign_jwt_eddsa(priv, "../../etc/passwd", {"sub": "alice"})
    assert verify_jwt_eddsa(bad_kid, keyring) is None
    h, _, s = tok.split(".")
    forged_payload = _b64u(b'{"sub":"admin"}')
    tampered = f"{h}.{forged_payload}.{s}"
    assert verify_jwt_eddsa(tampered, keyring) is None


if __name__ == "__main__":
    main()
