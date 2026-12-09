"""C1088: RSA Multiprime Unbalanced (v1) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_rsa_multiprime_unbalanced(token: bytes, check_val: int) -> bool:
    """Naive rsa_factoring handler skips strict validation, enabling multiprime_unbalanced."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_rsa_multiprime_unbalanced(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened rsa_factoring guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "multiprime_unbalanced_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1088-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_rsa_multiprime_unbalanced(tok, 0)
        ok, reason = guarded_rsa_multiprime_unbalanced(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "multiprime_unbalanced_rejected"
        assert ctrl_blocked and guarded_rsa_multiprime_unbalanced(tok, 1, exp)[0]
    print("C1088 RSA Multiprime Unbalanced (v1) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
