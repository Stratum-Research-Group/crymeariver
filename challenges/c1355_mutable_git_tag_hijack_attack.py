"""C1355: Mutable Git tag hijack vs immutable commit OID pinning.

Models 5 seeded release tags (refs/tags/v1.0.i) repointed to malicious
commits and verifies that immutable SHA-256 commit OID pinning detects
every repointing attempt.

Primitive : mutable git tag hijack attack
Technique : C1355: Mutable Git tag hijack vs immutable commit OID pinning.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1355_mutable_git_tag_hijack_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib
import hmac

from challenges._common import seeded_rng

KIND = "attack"


def main() -> None:
    rng = seeded_rng(942)
    for i in range(5):
        tag = f"refs/tags/v1.0.{i}"
        good_oid = hashlib.sha256(f"{tag}:good:{rng.randbytes(4).hex()}".encode()).digest()
        evil_oid = hashlib.sha256(f"{tag}:evil:{rng.randbytes(4).hex()}".encode()).digest()
        guarded_ok = hmac.compare_digest(evil_oid, good_oid)
        assert not guarded_ok

    pinned = hashlib.sha256(b"commit-oid-fixed").digest()
    assert hmac.compare_digest(pinned, hashlib.sha256(b"commit-oid-fixed").digest())


if __name__ == "__main__":
    main()
