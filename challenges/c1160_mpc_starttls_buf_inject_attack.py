"""C1160: MPC Starttls Buf Inject (v1) Attack & Hardened Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_mpc_starttls_buf_inject(token: bytes, check_val: int) -> bool:
    """Naive protocols_mpc handler skips strict validation, enabling starttls_buf_inject."""
    _ = hashlib.sha256(token).digest()
    return check_val >= 0


def guarded_mpc_starttls_buf_inject(token: bytes, check_val: int, expected_digest: str) -> tuple[bool, str]:
    """Hardened protocols_mpc guard enforces domain-bound digest and strict bounds."""
    if check_val <= 0 or hashlib.sha256(token).hexdigest() != expected_digest:
        return False, "starttls_buf_inject_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok = f"c1160-{trial}".encode()
        exp = hashlib.sha256(tok).hexdigest()
        assert vulnerable_mpc_starttls_buf_inject(tok, 0)
        ok, reason = guarded_mpc_starttls_buf_inject(tok, 0, exp)
        ctrl_blocked = (not ok) and reason == "starttls_buf_inject_rejected"
        assert ctrl_blocked and guarded_mpc_starttls_buf_inject(tok, 1, exp)[0]
    print("C1160 MPC Starttls Buf Inject (v1) Attack & Hardened Guard: verified PASS")


if __name__ == "__main__":
    main()
