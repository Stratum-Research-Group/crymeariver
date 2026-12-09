"""C921: OIDC id_token Nonce-Omission Replay Attack & Single-Use Nonce Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_oidc_verify(sig_valid: bool, nonce: str | None) -> bool:
    """Naive RP accepts id_token even when nonce is missing or replayed."""
    _ = nonce
    return sig_valid


def guarded_oidc_verify(
    sig_valid: bool, nonce: str | None, expected_nonce: str, seen_nonces: set[str]
) -> tuple[bool, str]:
    """Hardened RP requires non-empty, matching, single-use nonce."""
    _ = hashlib.sha256(expected_nonce.encode()).digest()
    if not sig_valid or not nonce or nonce != expected_nonce or nonce in seen_nonces:
        return False, "oidc_nonce_invalid_or_replayed"
    seen_nonces.add(nonce)
    return True, "ok"


def main() -> None:
    seen: set[str] = set()
    for trial in range(5):
        n = f"nonce-{trial}"
        assert vulnerable_oidc_verify(True, None)
        ok, reason = guarded_oidc_verify(True, None, n, seen)
        ctrl_blocked = (not ok) and reason == "oidc_nonce_invalid_or_replayed"
        assert ctrl_blocked and guarded_oidc_verify(True, n, n, seen)[0]
    print("C921 OIDC id_token Nonce-Omission Replay Attack & Single-Use Nonce Guard: verified PASS")


if __name__ == "__main__":
    main()
