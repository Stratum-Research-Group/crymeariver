"""C892: Ed25519 Non-Canonical S >= L & Small-Order Malleability Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"

ED25519_L = (1 << 252) + 27742317777372353535851937790883648493


def vulnerable_ed25519_verify(s_val: int) -> bool:
    """Naive verifier accepts S >= L (malleable S + L)."""
    return s_val > 0


def guarded_ed25519_verify(s_val: int, r_is_small_order: bool) -> tuple[bool, str]:
    """Hardened verifier enforces 0 <= S < L and rejects small-order R."""
    if r_is_small_order:
        return False, "small_order_r_rejected"
    if not (0 <= s_val < ED25519_L):
        return False, "non_canonical_s_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        s_valid = int.from_bytes(hashlib.sha256(f"ed-{trial}".encode()).digest()[:16], "big")
        s_malleated = s_valid + ED25519_L
        assert vulnerable_ed25519_verify(s_malleated)
        ok, reason = guarded_ed25519_verify(s_malleated, r_is_small_order=False)
        ctrl_blocked = (not ok) and reason == "non_canonical_s_rejected"
        assert ctrl_blocked
    print("C892 Ed25519 Non-Canonical S >= L & Small-Order Malleability Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
