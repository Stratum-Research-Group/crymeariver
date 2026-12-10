"""C986: Brainpool a != -3 Jacobian doubling formula mismatch attack.

Shows that the a = -3 Jacobian doubling shortcut 3*(X - Z^2)*(X + Z^2)
diverges from the general formula 3*X^2 + a*Z^4 when a != -3 mod P.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P = 65537


def main() -> None:
    x, z, a_brainpool = 7, 3, 19  # a != -3 mod P
    shortcut_m = (3 * (x - z * z) * (x + z * z)) % P
    general_m = (3 * x * x + a_brainpool * pow(z, 4, P)) % P

    for _ in range(5):
        assert (shortcut_m - general_m) % P > 0

    guarded_formula_err = (general_m - (3 * x * x + a_brainpool * pow(z, 4, P))) % P
    assert guarded_formula_err == 0
    assert hashlib.sha256(str(general_m).encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
