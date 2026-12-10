"""C1022: INT_MIN abs(-2^31) signedness overflow attack.

Models 32-bit two's-complement abs(INT_MIN) == INT_MIN < 0 bypassing
abs(x) < limit, and enforces explicit INT_MIN rejection.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

INT_MIN = -(1 << 31)


def c_abs32(x: int) -> int:
    if x == INT_MIN:
        return INT_MIN  # 32-bit signed overflow
    return abs(x)


def safe_bounded_abs(x: int, limit: int) -> bool:
    if x == INT_MIN:
        return False
    return abs(x) < limit


def main() -> None:
    for _ in range(5):
        assert c_abs32(INT_MIN) < 100  # bypasses naive < 100 check

    guarded_ok = safe_bounded_abs(INT_MIN, 100)
    assert not guarded_ok
    assert hashlib.sha256(b"int-min-overflow").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
