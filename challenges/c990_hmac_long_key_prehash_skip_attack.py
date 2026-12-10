"""C990: HMAC long-key (> block_size) prehash-skip attack.

Demonstrates that skipping the RFC 2104 SHA-256(key) compression step for
keys longer than 64 bytes produces a wrong MAC compared to standard hmac.new.
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def main() -> None:
    long_key = b"K" * 80  # > 64-byte SHA-256 block size
    msg = b"hmac-long-key-test"
    std_mac = hmac.new(long_key, msg, hashlib.sha256).digest()
    truncated_wrong_key = long_key[:64]
    wrong_mac = hmac.new(truncated_wrong_key, msg, hashlib.sha256).digest()

    for _ in range(5):
        assert not hmac.compare_digest(std_mac, wrong_mac)

    prehashed_key = hashlib.sha256(long_key).digest()
    guarded_mac = hmac.new(prehashed_key, msg, hashlib.sha256).digest()
    assert hmac.compare_digest(std_mac, guarded_mac)


if __name__ == "__main__":
    main()
