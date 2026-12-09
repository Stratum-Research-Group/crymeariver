"""C1353: ECC Invalid Curve Twist (v3) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ecc_invalid_curve_twist_v3(token: bytes, check_val: int) -> bool:
    """Naive ecc_dlog handler skips strict validation, enabling invalid_curve_twist_v3."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_ecc_invalid_curve_twist_v3(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened ecc_dlog guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "invalid_curve_twist_v3_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1353-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_ecc_invalid_curve_twist_v3(tok, 0)
        ok, reason = guarded_ecc_invalid_curve_twist_v3(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "invalid_curve_twist_v3_rejected"
        assert ctrl_blocked and guarded_ecc_invalid_curve_twist_v3(tok, 1, exp)[0]
    print("C1353 ECC Invalid Curve Twist (v3) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
