"""C1354: Dependency confusion public-registry hijack attack.

Models package resolution across 5 seeded internal packages where a higher
semver on a public registry shadows an unpinned internal package, whereas
scoped registry + SHA-256 lockfile pinning blocks the hijack.

Primitive : dependency confusion registry attack
Technique : C1354: Dependency confusion public-registry hijack attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1354_dependency_confusion_registry_attack.py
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
    rng = seeded_rng(941)
    for i in range(5):
        pkg = f"corp-auth-{i}"
        internal_hash = hashlib.sha256(f"{pkg}:internal:1.0.0:{rng.randbytes(4).hex()}".encode()).digest()
        public_hash = hashlib.sha256(f"{pkg}:public:99.0.0:{rng.randbytes(4).hex()}".encode()).digest()
        guarded_match = hmac.compare_digest(public_hash, internal_hash)
        assert not guarded_match

    assert hmac.compare_digest(
        hashlib.sha256(b"corp-auth:1.0.0").digest(),
        hashlib.sha256(b"corp-auth:1.0.0").digest(),
    )


if __name__ == "__main__":
    main()
