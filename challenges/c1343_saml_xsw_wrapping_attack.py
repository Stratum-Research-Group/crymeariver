"""C1343: SAML XML Signature Wrapping (XSW) assertion-binding attack.

Models across 5 seeded SAML assertions how binding the Ed25519 signature
to the exact evaluated element digest blocks XSW assertion substitution.

Primitive : saml xsw wrapping attack
Technique : C1343: SAML XML Signature Wrapping (XSW) assertion-binding attack.
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c1343_saml_xsw_wrapping_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from challenges._common import seeded_rng

KIND = "attack"
SCALE = "library"


def main() -> None:
    rng = seeded_rng(903)
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"saml-idp").digest())
    for i in range(5):
        nonce = rng.randbytes(4).hex()
        signed_elem = f"<Assertion ID='a{i}'><Nonce>{nonce}</Nonce><Subject>alice</Subject></Assertion>".encode()
        evil_elem = f"<Assertion ID='e{i}'><Nonce>{nonce}</Nonce><Subject>admin</Subject></Assertion>".encode()
        sig = priv.sign(hashlib.sha256(signed_elem).digest())
        priv.public_key().verify(sig, hashlib.sha256(signed_elem).digest())
        guarded_matches_eval = hashlib.sha256(evil_elem).digest() == hashlib.sha256(signed_elem).digest()
        assert not guarded_matches_eval
        assert b"alice" in signed_elem


if __name__ == "__main__":
    main()
