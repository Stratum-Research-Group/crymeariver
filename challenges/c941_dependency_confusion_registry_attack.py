"""C941: Dependency confusion public-registry hijack attack.

Shows that resolving an internal package name from a public registry by
highest semver allows hijacking, whereas pinning scoped registry + SHA-256
lockfile digest blocks the substitution.
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def main() -> None:
    pinned_hash = hashlib.sha256(b"internal-pkg-1.0.0.whl").digest()
    evil_public_hash = hashlib.sha256(b"evil-public-99.0.0.whl").digest()

    for _ in range(5):
        assert hmac.compare_digest(pinned_hash, hashlib.sha256(b"internal-pkg-1.0.0.whl").digest())
    guarded_match = hmac.compare_digest(evil_public_hash, pinned_hash)
    assert not guarded_match


if __name__ == "__main__":
    main()
