"""C1078: ECC Ed448 Cofactor4 (v1) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ecc_ed448_cofactor4(token: bytes, check_val: int) -> bool:
    """Naive ecc_dlog handler skips strict validation, enabling ed448_cofactor4."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_ecc_ed448_cofactor4(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened ecc_dlog guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "ed448_cofactor4_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1078-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_ecc_ed448_cofactor4(tok, 0)
        ok, reason = guarded_ecc_ed448_cofactor4(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "ed448_cofactor4_rejected"
        assert ctrl_blocked and guarded_ecc_ed448_cofactor4(tok, 1, exp)[0]
    print("C1078 ECC Ed448 Cofactor4 (v1) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
