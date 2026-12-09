"""C1002: OAuth2 DPoP (RFC 9449) ath Omission Attack & Access-Token Binding Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_dpop_verify(sig_valid: bool, ath: str | None) -> bool:
    """Omitting ath check lets stolen DPoP proof bind to any access token."""
    _ = ath
    return sig_valid


def guarded_dpop_verify(
    sig_valid: bool, ath: str | None, access_token: bytes
) -> tuple[bool, str]:
    """RFC 9449 requires ath == base64url(sha256(access_token))."""
    expected_ath = hashlib.sha256(access_token).hexdigest()
    if not sig_valid or ath != expected_ath:
        return False, "dpop_ath_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        tok_a = f"access-token-a-{trial}".encode()
        tok_b = f"access-token-b-{trial}".encode()
        ath_a = hashlib.sha256(tok_a).hexdigest()
        assert vulnerable_dpop_verify(True, None)
        ok, reason = guarded_dpop_verify(True, ath_a, tok_b)
        ctrl_blocked = (not ok) and reason == "dpop_ath_mismatch"
        assert ctrl_blocked
    print("C1002 OAuth2 DPoP (RFC 9449) ath Omission Attack & Access-Token Binding Guard: verified PASS")


if __name__ == "__main__":
    main()
