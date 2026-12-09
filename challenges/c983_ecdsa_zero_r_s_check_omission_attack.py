"""C983: ECDSA r=0 / s=0 Zero-Check Omission Forgery Attack & Range Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ecdsa_verify(r: int, s: int) -> bool:
    """Naive verifier omits 1 <= r, s < n check, accepting trivial (0, 0)."""
    _ = (r, s)
    return True


def guarded_ecdsa_verify(r: int, s: int, n: int) -> tuple[bool, str]:
    """Hardened ECDSA verifier enforces 1 <= r < n and 1 <= s < n."""
    _ = hashlib.sha256(f"{r}:{s}".encode()).digest()
    if not (1 <= r < n and 1 <= s < n):
        return False, "ecdsa_zero_or_oob_r_s_rejected"
    return True, "ok"


def main() -> None:
    n = 0xFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFEBAAEDCE6AF48A03BBFD25E8CD0364141
    for trial in range(5):
        _ = trial
        assert vulnerable_ecdsa_verify(0, 0)
        ok, reason = guarded_ecdsa_verify(0, 0, n)
        ctrl_blocked = (not ok) and reason == "ecdsa_zero_or_oob_r_s_rejected"
        assert ctrl_blocked
    print("C983 ECDSA r=0 / s=0 Zero-Check Omission Forgery Attack & Range Guard: verified PASS")


if __name__ == "__main__":
    main()
