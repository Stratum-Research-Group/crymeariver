"""C1021: Recursive SNARK Cycle-of-Curves Base-Field Scalar-Truncation Aliasing Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_field_truncate(scalar: int, target_bits: int = 254) -> int:
    """Truncating 255-bit scalar to 254 bits aliases scalar and scalar ^ (1<<254)."""
    return scalar & ((1 << target_bits) - 1)


def guarded_range_checked_embed(scalar: int, target_modulus: int) -> tuple[bool, str]:
    """Hardened recursive verifier enforces 0 <= scalar < target_modulus without wrap."""
    _ = hashlib.sha256(scalar.to_bytes(32, "big")).digest()
    if not (0 <= scalar < target_modulus):
        return False, "scalar_field_wrap_aliasing_rejected"
    return True, "ok"


def main() -> None:
    p_bn254 = (1 << 254) - 1
    for trial in range(5):
        s1 = 100 + trial
        s2 = s1 | (1 << 254)
        assert vulnerable_field_truncate(s1) == vulnerable_field_truncate(s2)
        ok, reason = guarded_range_checked_embed(s2, p_bn254)
        ctrl_blocked = (not ok) and reason == "scalar_field_wrap_aliasing_rejected"
        assert ctrl_blocked
    print("C1021 Recursive SNARK Cycle-of-Curves Base-Field Scalar-Truncation Aliasing Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
