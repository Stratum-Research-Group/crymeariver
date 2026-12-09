"""C1354: SYM Cbc Padding Oracle (v3) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_sym_cbc_padding_oracle_v3(token: bytes, check_val: int) -> bool:
    """Naive symmetric_hash handler skips strict validation, enabling cbc_padding_oracle_v3."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_sym_cbc_padding_oracle_v3(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened symmetric_hash guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "cbc_padding_oracle_v3_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1354-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_sym_cbc_padding_oracle_v3(tok, 0)
        ok, reason = guarded_sym_cbc_padding_oracle_v3(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "cbc_padding_oracle_v3_rejected"
        assert ctrl_blocked and guarded_sym_cbc_padding_oracle_v3(tok, 1, exp)[0]
    print("C1354 SYM Cbc Padding Oracle (v3) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
