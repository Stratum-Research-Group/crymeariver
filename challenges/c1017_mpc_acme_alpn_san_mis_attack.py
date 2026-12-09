"""C1017: MPC Acme Alpn San Mis (v1) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_mpc_acme_alpn_san_mis(token: bytes, check_val: int) -> bool:
    """Naive protocols_mpc handler skips strict validation, enabling acme_alpn_san_mis."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_mpc_acme_alpn_san_mis(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened protocols_mpc guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "acme_alpn_san_mis_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1017-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_mpc_acme_alpn_san_mis(tok, 0)
        ok, reason = guarded_mpc_acme_alpn_san_mis(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "acme_alpn_san_mis_rejected"
        assert ctrl_blocked and guarded_mpc_acme_alpn_san_mis(tok, 1, exp)[0]
    print("C1017 MPC Acme Alpn San Mis (v1) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
