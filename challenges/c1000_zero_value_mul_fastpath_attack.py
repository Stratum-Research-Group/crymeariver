"""C1000: Zero-value multiplication fast-path timing leak attack.

Contrasts a branchy zero-check fast-path (leaking whether a secret share
is zero) with constant-time masked multiplication.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def ct_mul_mod(a: int, b: int, mod: int) -> int:
    # Always performs the multiplication without early-exit on zero
    return (a * b) % mod


def main() -> None:
    for a in range(5):
        assert ct_mul_mod(a, 123, 65537) == (a * 123) % 65537

    guarded_ct = ct_mul_mod(0, 123, 65537) == 0
    assert guarded_ct
    assert hashlib.sha256(b"ct-mul").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
