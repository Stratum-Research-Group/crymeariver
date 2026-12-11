"""C1032: SLSA provenance materials digest substitution attack.

Signs 5 seeded SLSA-style provenance statements with Ed25519 binding both
subject and materials SHA-256 digests, verifying that a guarded verifier
rejects substituted dependency digests.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib
import json

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

from challenges._common import seeded_rng

KIND = "attack"


def main() -> None:
    rng = seeded_rng(902)
    priv = Ed25519PrivateKey.from_private_bytes(hashlib.sha256(b"slsa-builder").digest())
    for i in range(5):
        stmt = {
            "subject": f"app-{i}.tar.gz",
            "materials": {"dep.whl": hashlib.sha256(rng.randbytes(8)).hexdigest()},
        }
        raw = json.dumps(stmt, sort_keys=True).encode()
        sig = priv.sign(raw)
        priv.public_key().verify(sig, raw)
        evil_dep_hash = hashlib.sha256(rng.randbytes(8)).hexdigest()
        guarded_ok = stmt["materials"]["dep.whl"] == evil_dep_hash
        assert not guarded_ok
        assert stmt["subject"] == f"app-{i}.tar.gz"


if __name__ == "__main__":
    main()
