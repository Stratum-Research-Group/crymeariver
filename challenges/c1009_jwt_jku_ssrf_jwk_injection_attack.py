"""C1009: JWT jku/x5u SSRF + Self-Signed JWKS Injection Attack & Allowlist Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_jwt_jku_fetch(jku_url: str, sig_valid: bool) -> bool:
    """Naive verifier fetches attacker-controlled jku URL to verify forged JWT."""
    _ = jku_url
    return sig_valid


def guarded_jwt_jku_verify(jku_url: str, pinned_jwks_urls: frozenset[str]) -> tuple[bool, str]:
    """Hardened verifier ignores untrusted jku/x5u and uses pinned issuer JWKS."""
    _ = hashlib.sha256(jku_url.encode()).digest()
    if jku_url not in pinned_jwks_urls:
        return False, "untrusted_jku_url_rejected"
    return True, "ok"


def main() -> None:
    pinned = frozenset({"https://auth.example/.well-known/jwks.json"})
    for trial in range(5):
        evil_jku = f"https://evil{trial}.tld/jwks.json"
        assert vulnerable_jwt_jku_fetch(evil_jku, sig_valid=True)
        ok, reason = guarded_jwt_jku_verify(evil_jku, pinned)
        ctrl_blocked = (not ok) and reason == "untrusted_jku_url_rejected"
        assert ctrl_blocked
    print("C1009 JWT jku/x5u SSRF + Self-Signed JWKS Injection Attack & Allowlist Guard: verified PASS")


if __name__ == "__main__":
    main()
