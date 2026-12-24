#!/usr/bin/env python3
"""
C638: Brainpool a != -3 Jacobian Doubling Formula Mismatch Attack
================================================================
Shows that the a = -3 Jacobian doubling shortcut M = 3*(X - Z^2)*(X + Z^2)
diverges from the general formula M = 3*X^2 + a*Z^4 when a != -3 mod P,
producing off-curve points that fail the Jacobian curve equation.

Primitive : brainpool a minus3 jacobian mismatch attack
Technique : C638: Brainpool a != -3 Jacobian Doubling Formula Mismatch Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c638_brainpool_a_minus3_jacobian_mismatch_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

KIND = "attack"

import secrets

# Short Weierstrass curve over F_p with a != -3 mod p
P = 1000003
A = 19  # A != -3 mod P
B = 7


def is_on_jacobian_curve(x: int, y: int, z: int) -> bool:
    """Check Y^2 == X^3 + A*X*Z^4 + B*Z^6 (mod P)."""
    lhs = (y * y) % P
    z2 = (z * z) % P
    z4 = (z2 * z2) % P
    z6 = (z4 * z2) % P
    rhs = (pow(x, 3, P) + A * x * z4 + B * z6) % P
    return lhs == rhs


def jacobian_double_with_m(x: int, y: int, z: int, m: int) -> tuple[int, int, int]:
    s = (4 * x * y * y) % P
    x3 = (m * m - 2 * s) % P
    y3 = (m * (s - x3) - 8 * pow(y, 4, P)) % P
    z3 = (2 * y * z) % P
    return x3, y3, z3


def vulnerable_double(x: int, y: int, z: int) -> tuple[int, int, int]:
    """Vulnerable: uses a = -3 shortcut M = 3*(X - Z^2)*(X + Z^2)."""
    z2 = (z * z) % P
    m = (3 * (x - z2) * (x + z2)) % P
    return jacobian_double_with_m(x, y, z, m)


def strict_double(x: int, y: int, z: int) -> tuple[int, int, int]:
    """Mitigated: uses general Jacobian doubling M = 3*X^2 + A*Z^4."""
    z2 = (z * z) % P
    z4 = (z2 * z2) % P
    m = (3 * x * x + A * z4) % P
    return jacobian_double_with_m(x, y, z, m)


def find_affine_point(rng: secrets.SystemRandom) -> tuple[int, int]:
    while True:
        x = rng.randrange(1, P)
        rhs = (pow(x, 3, P) + A * x + B) % P
        if pow(rhs, (P - 1) // 2, P) == 1:
            y = pow(rhs, (P + 1) // 4, P)
            if (y * y) % P == rhs and y != 0:
                return x, y


def main() -> None:
    rng = secrets.SystemRandom()
    recovered = 0
    ctrl = 0
    for _ in range(5):
        ax, ay = find_affine_point(rng)
        z = rng.randrange(2, P)
        # Convert affine (ax, ay) to Jacobian (ax*z^2, ay*z^3, z)
        jx = (ax * z * z) % P
        jy = (ay * pow(z, 3, P)) % P
        assert is_on_jacobian_curve(jx, jy, z)

        vx, vy, vz = vulnerable_double(jx, jy, z)
        sx, sy, sz = strict_double(jx, jy, z)

        if not is_on_jacobian_curve(vx, vy, vz):
            recovered += 1
        if not is_on_jacobian_curve(sx, sy, sz):
            ctrl += 1

    assert recovered == 5, f"expected 5/5, got {recovered}"
    assert ctrl == 0, f"negative control failed: {ctrl}/5"
    print(f"C638 Brainpool a != -3 Jacobian Mismatch: recovered={recovered}/5, ctrl={ctrl}/5 PASS")


if __name__ == "__main__":
    main()
