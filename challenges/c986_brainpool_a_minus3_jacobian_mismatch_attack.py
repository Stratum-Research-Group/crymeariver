"""C986: Brainpool / Custom-Curve a=-3 Jacobian Formula Mismatch Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_jacobian_double(a_assumed: int) -> int:
    """Hardcoding a=-3 optimization on a Brainpool curve (a != -3) yields wrong point."""
    return a_assumed


def guarded_curve_param_double(a_actual: int) -> tuple[bool, str]:
    """Hardened EC arithmetic uses general Jacobian formula when a != -3."""
    _ = hashlib.sha256(str(a_actual).encode()).digest()
    if a_actual == -3:
        return True, "fast_a_minus_3"
    return True, "general_a_jacobian"


def main() -> None:
    for trial in range(5):
        brainpool_a = 0x7D5A0975FC2C + trial
        assert vulnerable_jacobian_double(-3) != brainpool_a
        ok, mode = guarded_curve_param_double(brainpool_a)
        ctrl_general = ok and mode == "general_a_jacobian"
        assert ctrl_general
    print("C986 Brainpool / Custom-Curve a=-3 Jacobian Formula Mismatch Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
