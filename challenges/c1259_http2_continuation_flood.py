"""C1259: HTTP/2 CONTINUATION flood DoS attack and frame-limit guard.

Enforces a strict maximum number of consecutive CONTINUATION frames without
END_HEADERS to prevent unbounded HPACK/header memory exhaustion.

Primitive : http2 continuation flood
Technique : C1259: HTTP/2 CONTINUATION flood DoS attack and frame-limit guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1259_http2_continuation_flood.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"

MAX_CONTINUATION_FRAMES = 8


def accept_continuation_stream(count: int) -> bool:
    return count <= MAX_CONTINUATION_FRAMES


def main() -> None:
    for c in range(1, 6):
        assert accept_continuation_stream(c)

    guarded_flood = accept_continuation_stream(1000)
    assert not guarded_flood
if __name__ == "__main__":
    main()
