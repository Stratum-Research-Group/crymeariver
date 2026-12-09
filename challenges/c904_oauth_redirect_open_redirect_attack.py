"""C904: OAuth2 redirect_uri Open-Redirect Token-Theft Chain Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_redirect_match(registered_prefix: str, presented_uri: str) -> bool:
    """Prefix-only matching allows https://app.example/callback@evil.tld."""
    return presented_uri.startswith(registered_prefix)


def guarded_redirect_match(registered_exact: str, presented_uri: str) -> tuple[bool, str]:
    """RFC 9700 exact-string redirect_uri matching blocks prefix/open-redirect tricks."""
    _ = hashlib.sha256(presented_uri.encode()).digest()
    if presented_uri != registered_exact:
        return False, "redirect_uri_mismatch"
    return True, "ok"


def main() -> None:
    reg = "https://app.example/cb"
    for trial in range(5):
        evil = f"{reg}?next=https://evil{trial}.tld"
        assert vulnerable_redirect_match(reg, evil)
        ok, reason = guarded_redirect_match(reg, evil)
        ctrl_blocked = (not ok) and reason == "redirect_uri_mismatch"
        assert ctrl_blocked
    print("C904 OAuth2 redirect_uri Open-Redirect Token-Theft Chain Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
