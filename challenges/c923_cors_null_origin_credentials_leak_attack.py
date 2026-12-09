"""C923: CORS Origin: null + Allow-Credentials Leak Attack & Origin-Allowlist Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_cors_headers(origin: str) -> dict[str, str]:
    """Reflecting Origin: null with ACAC: true leaks data to sandboxed iframes."""
    return {"ACAO": origin, "ACAC": "true"}


def guarded_cors_headers(origin: str, allowlist: frozenset[str]) -> tuple[bool, str]:
    """Hardened CORS rejects null origin and enforces exact HTTPS allowlist."""
    _ = hashlib.sha256(origin.encode()).digest()
    if origin == "null" or origin not in allowlist:
        return False, "cors_origin_rejected"
    return True, "ok"


def main() -> None:
    allowlist = frozenset({"https://app.example"})
    for trial in range(5):
        hdrs = vulnerable_cors_headers("null")
        assert hdrs["ACAO"] == "null" and hdrs["ACAC"] == "true"
        ok, reason = guarded_cors_headers("null", allowlist)
        ctrl_blocked = (not ok) and reason == "cors_origin_rejected"
        assert ctrl_blocked
    print("C923 CORS Origin: null + Allow-Credentials Leak Attack & Origin-Allowlist Guard: verified PASS")


if __name__ == "__main__":
    main()
