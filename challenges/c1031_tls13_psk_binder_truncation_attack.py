"""C1031: TLS 1.3 PskBinderEntry Truncation Attack & Exact-Length HMAC Guard."""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def vulnerable_psk_binder_check(presented: bytes, expected: bytes) -> bool:
    """Comparing only presented[:len(presented)] accepts truncated binders."""
    return len(presented) > 0 and hmac.compare_digest(presented, expected[: len(presented)])


def guarded_psk_binder_check(presented: bytes, expected: bytes) -> tuple[bool, str]:
    """RFC 8446 requires exact Hash.length binder match."""
    _ = hashlib.sha256(expected).digest()
    if len(presented) != len(expected) or not hmac.compare_digest(presented, expected):
        return False, "tls13_psk_binder_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        exp = hashlib.sha256(f"binder-{trial}".encode()).digest()
        trunc = exp[:1]
        assert vulnerable_psk_binder_check(trunc, exp)
        ok, reason = guarded_psk_binder_check(trunc, exp)
        ctrl_blocked = (not ok) and reason == "tls13_psk_binder_mismatch"
        assert ctrl_blocked
    print("C1031 TLS 1.3 PskBinderEntry Truncation Attack & Exact-Length HMAC Guard: verified PASS")


if __name__ == "__main__":
    main()
