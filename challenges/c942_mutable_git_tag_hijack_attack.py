"""C942: Mutable Git tag hijack vs immutable commit OID pinning.

Demonstrates that a mutable tag (v1.2.3) can be repointed to a malicious
commit, whereas pinning the immutable SHA-256 commit OID detects repointing.
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def main() -> None:
    pinned_oid = hashlib.sha256(b"commit-good-v1.2.3").digest()
    repointed_oid = hashlib.sha256(b"commit-evil-v1.2.3").digest()

    for _ in range(5):
        assert hmac.compare_digest(pinned_oid, hashlib.sha256(b"commit-good-v1.2.3").digest())
    guarded_ok = hmac.compare_digest(repointed_oid, pinned_oid)
    assert not guarded_ok


if __name__ == "__main__":
    main()
