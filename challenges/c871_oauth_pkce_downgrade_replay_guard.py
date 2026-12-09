"""C871: OAuth2/OIDC PKCE Downgrade & Auth-Code Replay Guard."""

from __future__ import annotations

import hashlib
import hmac

KIND = "model"


def verify_pkce_and_code(
    *,
    expected_method: str,
    presented_method: str,
    code_challenge: str,
    code_verifier: str,
    used_codes: set[str],
    auth_code: str,
) -> tuple[bool, str]:
    if auth_code in used_codes:
        return False, "auth_code_replayed"
    if expected_method != "S256" or presented_method != "S256":
        return False, "pkce_downgrade_rejected"
    digest = hashlib.sha256(code_verifier.encode("ascii")).hexdigest()
    if not hmac.compare_digest(digest, code_challenge):
        return False, "pkce_verifier_mismatch"
    used_codes.add(auth_code)
    return True, "ok"


def main() -> None:
    verifier = "dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"
    challenge = hashlib.sha256(verifier.encode("ascii")).hexdigest()
    used: set[str] = set()

    ok, reason = verify_pkce_and_code(
        expected_method="S256",
        presented_method="S256",
        code_challenge=challenge,
        code_verifier=verifier,
        used_codes=used,
        auth_code="code-1",
    )
    assert ok and reason == "ok"

    ok2, reason2 = verify_pkce_and_code(
        expected_method="S256",
        presented_method="plain",
        code_challenge=challenge,
        code_verifier=verifier,
        used_codes=used,
        auth_code="code-2",
    )
    assert not ok2 and reason2 == "pkce_downgrade_rejected"

    ok3, reason3 = verify_pkce_and_code(
        expected_method="S256",
        presented_method="S256",
        code_challenge=challenge,
        code_verifier=verifier,
        used_codes=used,
        auth_code="code-1",
    )
    assert not ok3 and reason3 == "auth_code_replayed"
    print("C871 OAuth2/OIDC PKCE Downgrade & Auth-Code Replay Guard: verified PASS")


if __name__ == "__main__":
    main()
