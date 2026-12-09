"""C922: WebAuthn rpIdHash Subdomain-Confusion Attack & Exact-Domain Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_rpid_check(rp_id: str, origin_host: str) -> bool:
    """Naive suffix check allows evil.app.tld to impersonate app.tld."""
    return origin_host.endswith(rp_id)


def guarded_rpid_check(rp_id_hash: bytes, effective_domain: str) -> tuple[bool, str]:
    """WebAuthn enforces exact rpIdHash == SHA256(effective_domain)."""
    if rp_id_hash != hashlib.sha256(effective_domain.encode()).digest():
        return False, "rpid_hash_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        evil_host = f"evil{trial}.app.tld"
        assert vulnerable_rpid_check("app.tld", evil_host)
        ok, reason = guarded_rpid_check(hashlib.sha256(evil_host.encode()).digest(), "app.tld")
        ctrl_blocked = (not ok) and reason == "rpid_hash_mismatch"
        assert ctrl_blocked
    print("C922 WebAuthn rpIdHash Subdomain-Confusion Attack & Exact-Domain Guard: verified PASS")


if __name__ == "__main__":
    main()
