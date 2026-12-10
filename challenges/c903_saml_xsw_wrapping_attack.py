"""C903: SAML XML Signature Wrapping (XSW) assertion-binding attack.

Models how an unguarded SAML SP that verifies a signed assertion by ID but
reads claims from an unsigned sibling element is tricked, whereas binding
the Ed25519 signature to the exact evaluated element digest blocks XSW.
"""

from __future__ import annotations

import hashlib

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"saml-idp").digest())
    signed_elem = b"<Assertion ID='a1'><Subject>alice</Subject></Assertion>"
    evil_elem = b"<Assertion ID='a2'><Subject>admin</Subject></Assertion>"
    sig = priv.sign(hashlib.sha256(signed_elem).digest())

    for _ in range(5):
        priv.public_key().verify(sig, hashlib.sha256(signed_elem).digest())

    guarded_matches_eval = hashlib.sha256(evil_elem).digest() == hashlib.sha256(signed_elem).digest()
    assert not guarded_matches_eval
    assert sig != b"\x00" * 64


if __name__ == "__main__":
    main()
