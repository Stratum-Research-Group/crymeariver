"""C939: RPKI ROA maxLength BGP sub-prefix hijack attack.

Demonstrates that an overly permissive RPKI ROA (maxLength=24 on a /16 prefix)
allows a rogue /24 announcement, whereas tight maxLength == prefix_len blocks it.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def roa_allows(prefix_len: int, max_length: int, announced_len: int) -> bool:
    return prefix_len <= announced_len <= max_length


def main() -> None:
    for _ in range(5):
        assert roa_allows(16, 24, 24)  # permissive ROA allows /24 hijack

    guarded_tight = roa_allows(16, 16, 24)
    assert not guarded_tight
    assert hashlib.sha256(b"192.0.2.0/24").digest() != hashlib.sha256(b"192.0.0.0/16").digest()


if __name__ == "__main__":
    main()
