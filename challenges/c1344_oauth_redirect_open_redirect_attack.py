"""C1344: OAuth redirect_uri prefix-match open-redirect attack.

Demonstrates across 5 seeded callback URLs that prefix matching accepts
attacker-controlled lookalike domains, whereas exact SHA-256 matching
rejects the open redirect.

Primitive : oauth redirect open redirect attack
Technique : C1344: OAuth redirect_uri prefix-match open-redirect attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1344_oauth_redirect_open_redirect_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from challenges._common import seeded_rng

KIND = "attack"


def main() -> None:
    rng = seeded_rng(904)
    for i in range(5):
        registered = f"https://app-{i}.example.com/cb"
        evil_redirect = f"{registered}.{rng.randbytes(4).hex()}.evil.test"
        assert evil_redirect.startswith(registered)
        guarded_exact = (
            hashlib.sha256(evil_redirect.encode()).digest()
            == hashlib.sha256(registered.encode()).digest()
        )
        assert not guarded_exact


if __name__ == "__main__":
    main()
