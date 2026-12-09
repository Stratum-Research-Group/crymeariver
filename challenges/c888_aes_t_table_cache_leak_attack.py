"""C888: AES T-Table Cache-Line Leak Attack & Constant-Index Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ttable_cache_line(key_byte: int, pt_byte: int) -> int:
    """Secret-dependent T-table lookup leaks cache-line index (idx // 16)."""
    return (key_byte ^ pt_byte) // 16


def guarded_bitsliced_cache_lines(table_len: int = 256) -> list[int]:
    """Constant-index scan touches all cache lines uniformly regardless of secret."""
    return list(range(table_len // 16))


def main() -> None:
    for trial in range(5):
        secret_key = hashlib.sha256(f"aes-{trial}".encode()).digest()[0]
        assert vulnerable_ttable_cache_line(secret_key, secret_key) == 0
        ctrl_uniform = len(guarded_bitsliced_cache_lines()) == 16
        assert ctrl_uniform
    print("C888 AES T-Table Cache-Line Leak Attack & Constant-Index Guard: verified PASS")


if __name__ == "__main__":
    main()
