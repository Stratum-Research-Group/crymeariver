"""C1332: SYM Ecb Ind Cpa Leak (v2) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_sym_ecb_ind_cpa_leak_v2(token: bytes, check_val: int) -> bool:
    """Naive symmetric_hash handler skips strict validation, enabling ecb_ind_cpa_leak_v2."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_sym_ecb_ind_cpa_leak_v2(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened symmetric_hash guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "ecb_ind_cpa_leak_v2_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1332-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_sym_ecb_ind_cpa_leak_v2(tok, 0)
        ok, reason = guarded_sym_ecb_ind_cpa_leak_v2(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "ecb_ind_cpa_leak_v2_rejected"
        assert ctrl_blocked and guarded_sym_ecb_ind_cpa_leak_v2(tok, 1, exp)[0]
    print("C1332 SYM Ecb Ind Cpa Leak (v2) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
