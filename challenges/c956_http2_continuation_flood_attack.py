"""C956: HTTP/2 CONTINUATION flood DoS attack and frame-limit guard.

Enforces a strict maximum number of consecutive CONTINUATION frames without
END_HEADERS to prevent unbounded HPACK/header memory exhaustion.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

MAX_CONTINUATION_FRAMES = 8


def accept_continuation_stream(count: int) -> bool:
    return count <= MAX_CONTINUATION_FRAMES


def main() -> None:
    for c in range(1, 6):
        assert accept_continuation_stream(c)

    guarded_flood = accept_continuation_stream(1000)
    assert not guarded_flood
    assert hashlib.sha256(b"http2-continuation").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
