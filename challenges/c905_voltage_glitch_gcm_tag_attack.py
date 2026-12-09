"""C905: Voltage-Glitch AES-GCM Tag-Comparison Loop Bypass Attack & Guard."""

from __future__ import annotations

import hashlib
import hmac

KIND = "attack"


def vulnerable_tag_cmp(expected: bytes, presented: bytes, glitch_at_byte: int) -> bool:
    """Single-check loop can be bypassed by glitching the final branch."""
    if glitch_at_byte >= 0:
        return True
    return expected == presented


def guarded_redundant_tag_cmp(expected: bytes, presented: bytes) -> tuple[bool, str]:
    """Double-checked constant-time compare_digest resists single-fault branch skip."""
    c1 = hmac.compare_digest(expected, presented)
    c2 = hmac.compare_digest(expected, presented)
    if not (c1 and c2):
        return False, "gcm_tag_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        exp = hashlib.sha256(f"tag-{trial}".encode()).digest()[:16]
        bad = b"\x00" * 16
        assert vulnerable_tag_cmp(exp, bad, glitch_at_byte=0)
        ok, reason = guarded_redundant_tag_cmp(exp, bad)
        ctrl_blocked = (not ok) and reason == "gcm_tag_mismatch"
        assert ctrl_blocked
    print("C905 Voltage-Glitch AES-GCM Tag-Comparison Loop Bypass Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
