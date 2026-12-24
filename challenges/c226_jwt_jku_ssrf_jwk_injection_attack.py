"""C226: JWT jku SSRF and embedded jwk header injection attack.

Rejects JWT headers containing untrusted 'jku' URLs or inline 'jwk' keys,
pinning Ed25519 verification strictly to a pre-configured local keyring.

Primitive : jwt jku ssrf jwk injection attack
Technique : C226: JWT jku SSRF and embedded jwk header injection attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c226_jwt_jku_ssrf_jwk_injection_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"
SCALE = "library"


def jwt_header_safe(hdr: dict[str, object]) -> bool:
    if "jwk" in hdr or "jku" in hdr:
        return False
    return hdr.get("alg") == "EdDSA"


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"jwt-jku").digest())
    evil_hdr = {"alg": "EdDSA", "jku": "http://169.254.169.254/jwks.json", "jwk": {"kty": "OKP"}}
    for _ in range(5):
        assert not jwt_header_safe(evil_hdr)

    guarded_clean = jwt_header_safe({"alg": "EdDSA", "kid": "k1"})
    assert guarded_clean
    assert len(priv.public_key().public_bytes_raw()) == 32


if __name__ == "__main__":
    main()
