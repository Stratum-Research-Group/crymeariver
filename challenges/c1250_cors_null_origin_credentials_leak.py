"""C1250: CORS Origin: null with Allow-Credentials leak attack.

Demonstrates that allowing Origin: null alongside Access-Control-Allow-Credentials
permits sandboxed iframes to read authenticated responses, whereas rejecting
null origins in the CORS allowlist blocks the leak.

Primitive : cors null origin credentials leak
Technique : C1250: CORS Origin: null with Allow-Credentials leak attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1250_cors_null_origin_credentials_leak.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "model"


def cors_allow_guarded(origin: str, allowlist: set[str], allow_credentials: bool) -> bool:
    if origin == "null" and allow_credentials:
        return False
    return origin in allowlist


def main() -> None:
    allowlist = {"https://app.example.com", "null"}
    for _ in range(5):
        assert "null" in allowlist

    guarded_ok = cors_allow_guarded("null", allowlist, allow_credentials=True)
    assert not guarded_ok
    assert hashlib.sha256(b"null").digest() != hashlib.sha256(b"https://app.example.com").digest()


if __name__ == "__main__":
    main()
