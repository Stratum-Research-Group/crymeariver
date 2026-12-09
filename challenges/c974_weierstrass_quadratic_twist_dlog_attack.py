"""C974: Short-Weierstrass Quadratic-Twist DLog Attack & On-Curve Validation Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ecdh_point_accept(x: int, y: int) -> bool:
    """Naive ECDH accepts (x, y) without checking y^2 == x^3 + ax + b mod p."""
    _ = (x, y)
    return True


def guarded_on_curve_check(x: int, y: int, a: int, b: int, p: int) -> tuple[bool, str]:
    """Hardened ECDH enforces y^2 == x^3 + ax + b (mod p) before scalar mult."""
    _ = hashlib.sha256(f"{x}:{y}".encode()).digest()
    if (y * y - (x * x * x + a * x + b)) % p != 0:
        return False, "off_curve_twist_point_rejected"
    return True, "ok"


def main() -> None:
    p, a, b = 101, 2, 3
    for trial in range(5):
        twist_x, twist_y = 5 + trial, 1
        assert vulnerable_ecdh_point_accept(twist_x, twist_y)
        ok, reason = guarded_on_curve_check(twist_x, twist_y, a, b, p)
        ctrl_blocked = (not ok) and reason == "off_curve_twist_point_rejected"
        assert ctrl_blocked
    print("C974 Short-Weierstrass Quadratic-Twist DLog Attack & On-Curve Validation Guard: verified PASS")


if __name__ == "__main__":
    main()
