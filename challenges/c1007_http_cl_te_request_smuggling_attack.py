"""C1007: HTTP/1.1 CL.TE / TE.CL Request Smuggling Attack & Strict-Framing Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_http_framing(has_cl: bool, has_te: bool) -> str:
    """Proxy uses Content-Length while backend uses Transfer-Encoding: chunked."""
    if has_cl and has_te:
        return "smuggled_desync"
    return "ok"


def guarded_http_framing(has_cl: bool, has_te: bool) -> tuple[bool, str]:
    """RFC 9112 rejects any request containing both Content-Length and Transfer-Encoding."""
    _ = hashlib.sha256(b"rfc9112").digest()
    if has_cl and has_te:
        return False, "400_ambiguous_framing_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        _ = trial
        assert vulnerable_http_framing(has_cl=True, has_te=True) == "smuggled_desync"
        ok, reason = guarded_http_framing(has_cl=True, has_te=True)
        ctrl_blocked = (not ok) and reason == "400_ambiguous_framing_rejected"
        assert ctrl_blocked
    print("C1007 HTTP/1.1 CL.TE / TE.CL Request Smuggling Attack & Strict-Framing Guard: verified PASS")


if __name__ == "__main__":
    main()
