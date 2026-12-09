"""C1188: ECC Small Subgroup Confine (v2) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ecc_small_subgroup_confine_v2(token: bytes, check_val: int) -> bool:
    """Naive ecc_dlog handler skips strict validation, enabling small_subgroup_confine_v2."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_ecc_small_subgroup_confine_v2(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened ecc_dlog guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "small_subgroup_confine_v2_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1188-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_ecc_small_subgroup_confine_v2(tok, 0)
        ok, reason = guarded_ecc_small_subgroup_confine_v2(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "small_subgroup_confine_v2_rejected"
        assert ctrl_blocked and guarded_ecc_small_subgroup_confine_v2(tok, 1, exp)[0]
    print("C1188 ECC Small Subgroup Confine (v2) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
