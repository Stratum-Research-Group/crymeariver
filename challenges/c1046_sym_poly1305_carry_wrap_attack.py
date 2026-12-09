"""C1046: SYM Poly1305 Carry Wrap (v1) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_sym_poly1305_carry_wrap(token: bytes, check_val: int) -> bool:
    """Naive symmetric_hash handler skips strict validation, enabling poly1305_carry_wrap."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_sym_poly1305_carry_wrap(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened symmetric_hash guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "poly1305_carry_wrap_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1046-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_sym_poly1305_carry_wrap(tok, 0)
        ok, reason = guarded_sym_poly1305_carry_wrap(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "poly1305_carry_wrap_rejected"
        assert ctrl_blocked and guarded_sym_poly1305_carry_wrap(tok, 1, exp)[0]
    print("C1046 SYM Poly1305 Carry Wrap (v1) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
