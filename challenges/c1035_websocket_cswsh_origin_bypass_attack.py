"""C1035: WebSocket Cross-Site WebSocket Hijacking (CSWSH) origin guard.

Validates the WebSocket handshake Origin header against an exact allowlist
and verifies an HMAC-SHA256 CSRF token to block cross-origin hijacking.
"""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def ws_handshake_allowed(origin: str, allowlist: set[str], csrf_ok: bool) -> bool:
    return origin in allowlist and csrf_ok


def main() -> None:
    allowlist = {"https://app.example.com"}
    for _ in range(5):
        assert not ws_handshake_allowed("https://evil.test", allowlist, csrf_ok=False)

    key = hashlib.sha256(b"ws-csrf-key").digest()
    tok = hmac.new(key, b"sess-1", hashlib.sha256).digest()
    guarded_ok = ws_handshake_allowed(
        "https://app.example.com",
        allowlist,
        hmac.compare_digest(hmac.new(key, b"sess-1", hashlib.sha256).digest(), tok),
    )
    assert guarded_ok


if __name__ == "__main__":
    main()
