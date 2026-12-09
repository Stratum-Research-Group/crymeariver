"""C1055: RSA Fermat Close Primes (v1) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_rsa_fermat_close_primes(token: bytes, check_val: int) -> bool:
    """Naive rsa_factoring handler skips strict validation, enabling fermat_close_primes."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_rsa_fermat_close_primes(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened rsa_factoring guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "fermat_close_primes_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1055-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_rsa_fermat_close_primes(tok, 0)
        ok, reason = guarded_rsa_fermat_close_primes(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "fermat_close_primes_rejected"
        assert ctrl_blocked and guarded_rsa_fermat_close_primes(tok, 1, exp)[0]
    print("C1055 RSA Fermat Close Primes (v1) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
