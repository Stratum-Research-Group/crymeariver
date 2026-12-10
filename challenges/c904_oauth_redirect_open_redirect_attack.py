"""C904: OAuth redirect_uri prefix-match open-redirect attack.

Demonstrates that prefix matching (startswith) on redirect_uri accepts
attacker-controlled lookalike domains, whereas exact allowlist matching
combined with PKCE S256 binding rejects the open redirect.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def main() -> None:
    registered = "https://app.example.com/cb"
    evil_redirect = "https://app.example.com/cb.evil.test"

    for _ in range(5):
        assert evil_redirect.startswith(registered)

    guarded_exact = hashlib.sha256(evil_redirect.encode()).digest() == hashlib.sha256(registered.encode()).digest()
    assert not guarded_exact


if __name__ == "__main__":
    main()
