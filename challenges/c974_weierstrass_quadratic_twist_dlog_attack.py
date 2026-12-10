"""C974: Weierstrass quadratic-twist invalid-curve point validation attack.

Checks the short-Weierstrass curve equation y^2 == x^3 + a*x + b mod P
and rejects an off-curve twist point that would otherwise leak sk mod r.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P = 65537
A = 2
B = 3


def on_curve(x: int, y: int) -> bool:
    return (y * y) % P == (pow(x, 3, P) + A * x + B) % P


def main() -> None:
    # For x=1: rhs = 1 + 2 + 3 = 6; y=0 is off-curve (0 != 6)
    for _ in range(5):
        assert not on_curve(1, 0)

    guarded_rejected = not on_curve(1, 0)
    assert guarded_rejected
    assert hashlib.sha256(b"twist-point-1-0").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
