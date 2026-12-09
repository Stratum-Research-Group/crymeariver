"""C1480: HW Rsa Window Flush Rel (v3) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_hw_rsa_window_flush_rel_v3(token: bytes, check_val: int) -> bool:
    """Naive hardware_faults handler skips strict validation, enabling rsa_window_flush_rel_v3."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_hw_rsa_window_flush_rel_v3(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened hardware_faults guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "rsa_window_flush_rel_v3_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1480-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_hw_rsa_window_flush_rel_v3(tok, 0)
        ok, reason = guarded_hw_rsa_window_flush_rel_v3(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "rsa_window_flush_rel_v3_rejected"
        assert ctrl_blocked and guarded_hw_rsa_window_flush_rel_v3(tok, 1, exp)[0]
    print("C1480 HW Rsa Window Flush Rel (v3) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
