"""C990: HMAC Key-Length > Block-Size Pre-Hash Omission Attack & RFC 2104 Guard."""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def vulnerable_hmac_key_pad(key: bytes, block_size: int = 64) -> bytes:
    """Truncating key > block_size instead of hashing H(key) weakens key entropy."""
    return key[:block_size].ljust(block_size, b"\x00")


def guarded_hmac_key_pad(key: bytes, msg: bytes) -> bytes:
    """RFC 2104 hashes keys longer than block_size before XORing ipad/opad."""
    return hmac.new(key, msg, hashlib.sha256).digest()


def main() -> None:
    for trial in range(5):
        long_key_a = b"A" * 64 + f"suffix-a-{trial}".encode()
        long_key_b = b"A" * 64 + f"suffix-b-{trial}".encode()
        assert vulnerable_hmac_key_pad(long_key_a) == vulnerable_hmac_key_pad(long_key_b)
        ctrl_distinct = guarded_hmac_key_pad(long_key_a, b"m") != guarded_hmac_key_pad(long_key_b, b"m")
        assert ctrl_distinct
    print("C990 HMAC Key-Length > Block-Size Pre-Hash Omission Attack & RFC 2104 Guard: verified PASS")


if __name__ == "__main__":
    main()
