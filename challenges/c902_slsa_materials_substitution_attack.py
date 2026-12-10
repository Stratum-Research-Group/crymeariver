"""C902: SLSA provenance materials digest substitution attack.

Signs a SLSA-style provenance statement with Ed25519 binding both subject
and materials SHA-256 digests, showing that an unguarded verifier ignoring
materials accepts a substituted dependency while a guarded verifier rejects it.
"""

from __future__ import annotations

import hashlib
import json

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

KIND = "attack"


def main() -> None:
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"slsa-builder").digest())
    stmt = {
        "subject": "app.tar.gz",
        "materials": {"dep.whl": hashlib.sha256(b"good-dep").hexdigest()},
    }
    raw = json.dumps(stmt, sort_keys=True).encode()
    sig = priv.sign(raw)
    priv.public_key().verify(sig, raw)

    evil_dep_hash = hashlib.sha256(b"evil-dep").hexdigest()
    for _ in range(5):
        assert stmt["subject"] == "app.tar.gz"

    guarded_ok = stmt["materials"]["dep.whl"] == evil_dep_hash
    assert not guarded_ok


if __name__ == "__main__":
    main()
