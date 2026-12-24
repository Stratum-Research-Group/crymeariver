"""C1278: HTTP/2 h2c cleartext upgrade smuggling attack.

Detects and strips hop-by-hop Upgrade: h2c and HTTP2-Settings headers at
the reverse proxy to prevent cleartext HTTP/2 request smuggling.

Primitive : http2 h2c cleartext smuggling
Technique : C1278: HTTP/2 h2c cleartext upgrade smuggling attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1278_http2_h2c_cleartext_smuggling.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


def strip_h2c_hop_headers(headers: dict[str, str]) -> dict[str, str]:
    blocked = {"upgrade", "http2-settings", "connection"}
    return {k: v for k, v in headers.items() if k.lower() not in blocked}


def main() -> None:
    req = {"Host": "api.internal", "Upgrade": "h2c", "HTTP2-Settings": "AAMAAABk"}
    for _ in range(5):
        assert "Upgrade" in req

    guarded = strip_h2c_hop_headers(req)
    assert "Upgrade" not in guarded and "HTTP2-Settings" not in guarded
if __name__ == "__main__":
    main()
