"""C1034: HTTP/2 h2c cleartext upgrade smuggling attack.

Detects and strips hop-by-hop Upgrade: h2c and HTTP2-Settings headers at
the reverse proxy to prevent cleartext HTTP/2 request smuggling.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def strip_h2c_hop_headers(headers: dict[str, str]) -> dict[str, str]:
    blocked = {"upgrade", "http2-settings", "connection"}
    return {k: v for k, v in headers.items() if k.lower() not in blocked}


def main() -> None:
    req = {"Host": "api.internal", "Upgrade": "h2c", "HTTP2-Settings": "AAMAAABk"}
    for _ in range(5):
        assert "Upgrade" in req

    guarded = strip_h2c_hop_headers(req)
    assert "Upgrade" not in guarded and "HTTP2-Settings" not in guarded
    assert hashlib.sha256(b"h2c-stripped").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
