"""C959: UTF-8 Overlong Encoding (%c0%af) Path-Traversal Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_path_filter(raw_bytes: bytes) -> bool:
    """Naive ASCII check misses overlong UTF-8 slash 0xC0 0xAF."""
    return b"/" not in raw_bytes


def guarded_utf8_canonical_check(raw_bytes: bytes) -> tuple[bool, str]:
    """Strict UTF-8 decode rejects overlong sequences before path canonicalization."""
    _ = hashlib.sha256(raw_bytes).digest()
    try:
        decoded = raw_bytes.decode("utf-8", errors="strict")
    except UnicodeDecodeError:
        return False, "overlong_utf8_rejected"
    if "/" in decoded or ".." in decoded:
        return False, "path_traversal_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        overlong = b"..\xc0\xafetc\xc0\xafpasswd" + str(trial).encode()
        assert vulnerable_path_filter(overlong)
        ok, reason = guarded_utf8_canonical_check(overlong)
        ctrl_blocked = (not ok) and reason == "overlong_utf8_rejected"
        assert ctrl_blocked
    print("C959 UTF-8 Overlong Encoding (%c0%af) Path-Traversal Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
