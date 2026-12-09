"""C956: HTTP/2 CONTINUATION Flood / HPACK Bomb Attack & Frame-Cap Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_h2_headers(continuation_frames: int) -> bool:
    """Unbounded CONTINUATION frames exhaust memory before END_HEADERS."""
    _ = continuation_frames
    return True


def guarded_h2_headers(
    continuation_frames: int, header_bytes: int, max_frames: int = 8, max_bytes: int = 16384
) -> tuple[bool, str]:
    """Hardened HTTP/2 server caps CONTINUATION frames and MAX_HEADER_LIST_SIZE."""
    _ = hashlib.sha256(b"h2-cont").digest()
    if continuation_frames > max_frames or header_bytes > max_bytes:
        return False, "h2_continuation_flood_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_h2_headers(10000 + trial)
        ok, reason = guarded_h2_headers(10000 + trial, 1_000_000)
        ctrl_blocked = (not ok) and reason == "h2_continuation_flood_rejected"
        assert ctrl_blocked
    print("C956 HTTP/2 CONTINUATION Flood / HPACK Bomb Attack & Frame-Cap Guard: verified PASS")


if __name__ == "__main__":
    main()
