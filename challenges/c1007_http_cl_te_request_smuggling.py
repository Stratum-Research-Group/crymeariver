"""C1007: HTTP CL.TE request smuggling attack and RFC 9112 rejection guard.

Detects ambiguous HTTP requests containing both Content-Length and
Transfer-Encoding headers (RFC 9112 Section 6.3), rejecting smuggling attempts.
"""

from __future__ import annotations


KIND = "model"


def http_headers_unambiguous(headers: dict[str, str]) -> bool:
    keys = {k.lower() for k in headers}
    return not ("content-length" in keys and "transfer-encoding" in keys)


def main() -> None:
    smuggled = {"Content-Length": "4", "Transfer-Encoding": "chunked"}
    for _ in range(5):
        assert not http_headers_unambiguous(smuggled)

    guarded_clean = http_headers_unambiguous({"Content-Length": "16"})
    assert guarded_clean
if __name__ == "__main__":
    main()
