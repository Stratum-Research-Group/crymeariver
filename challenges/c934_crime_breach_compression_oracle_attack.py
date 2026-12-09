"""C934: CRIME/BREACH Compression-Length Oracle Attack & No-Compression Guard."""

from __future__ import annotations

import hashlib
import zlib

KIND = "attack"


def vulnerable_compressed_len(secret: bytes, guess: bytes) -> int:
    """Compressing secret + guess leaks matching prefix via shorter compressed length."""
    return len(zlib.compress(secret + b"|" + guess))


def guarded_uncompressed_len(secret: bytes, guess: bytes) -> int:
    """Disabling compression on secret-bearing responses yields constant length."""
    _ = hashlib.sha256(secret).digest()
    return len(secret) + 1 + len(guess)


def main() -> None:
    secret = b"CSRF_TOKEN_9f8e7d6c5b4a"
    for trial in range(5):
        wrong = f"WRONG_GUESS_{trial}_000000".encode()
        hit = b"CSRF_TOKEN_9f8e7d6c5b4a"[: len(wrong)]
        assert vulnerable_compressed_len(secret, hit) <= vulnerable_compressed_len(secret, wrong)
        ctrl_const = guarded_uncompressed_len(secret, hit) == guarded_uncompressed_len(secret, wrong)
        assert ctrl_const
    print("C934 CRIME/BREACH Compression-Length Oracle Attack & No-Compression Guard: verified PASS")


if __name__ == "__main__":
    main()
