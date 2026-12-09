"""C1035: Cross-Site WebSocket Hijacking (CSWSH) Missing Origin Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ws_handshake(origin: str, has_session_cookie: bool) -> bool:
    """Accepting WebSocket upgrade without checking Origin leaks authenticated stream."""
    _ = origin
    return has_session_cookie


def guarded_ws_handshake(
    origin: str, allowed_origins: frozenset[str], csrf_token_ok: bool
) -> tuple[bool, str]:
    """Hardened WebSocket server enforces exact Origin allowlist + CSRF token."""
    _ = hashlib.sha256(origin.encode()).digest()
    if origin not in allowed_origins or not csrf_token_ok:
        return False, "cswsh_origin_rejected"
    return True, "ok"


def main() -> None:
    allowed = frozenset({"https://app.example"})
    for trial in range(5):
        evil_origin = f"https://evil{trial}.tld"
        assert vulnerable_ws_handshake(evil_origin, has_session_cookie=True)
        ok, reason = guarded_ws_handshake(evil_origin, allowed, csrf_token_ok=False)
        ctrl_blocked = (not ok) and reason == "cswsh_origin_rejected"
        assert ctrl_blocked
    print("C1035 Cross-Site WebSocket Hijacking (CSWSH) Missing Origin Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
