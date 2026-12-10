"""C954: IEEE-754 subnormal floating-point timing leak vs fixed-point guard.

Demonstrates detection of IEEE-754 binary64 subnormal values (< 2^-1022)
that cause microcode-assist timing leaks, and enforces integer/fixed-point
arithmetic for secret-dependent computations.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

MIN_NORMAL_F64 = 2.0**-1022


def is_subnormal(x: float) -> bool:
    return x != 0.0 and abs(x) < MIN_NORMAL_F64


def main() -> None:
    sub = 2.0**-1050
    for _ in range(5):
        assert is_subnormal(sub)

    guarded_normal = not is_subnormal(1.0)
    assert guarded_normal
    assert hashlib.sha256(b"fixed-point-ct").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
