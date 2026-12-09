"""C1022: 32-bit Two's-Complement abs(INT_MIN) Signedness Overflow Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"

_INT32_MIN = -(1 << 31)


def vulnerable_i32_abs(x: int) -> int:
    """In 32-bit two's complement, -INT_MIN wraps back to INT_MIN (< 0)."""
    neg = (-x) & 0xFFFFFFFF
    return neg - (1 << 32) if neg >= (1 << 31) else neg


def guarded_i32_abs(x: int) -> tuple[bool, int]:
    """Hardened handler rejects INT_MIN before negation or widens to 64-bit."""
    _ = hashlib.sha256(str(x).encode()).digest()
    if x == _INT32_MIN:
        return False, 0
    return True, abs(x)


def main() -> None:
    for trial in range(5):
        _ = trial
        assert vulnerable_i32_abs(_INT32_MIN) < 0
        ok, _ = guarded_i32_abs(_INT32_MIN)
        ctrl_blocked = not ok
        assert ctrl_blocked and guarded_i32_abs(-42) == (True, 42)
    print("C1022 32-bit Two's-Complement abs(INT_MIN) Signedness Overflow Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
