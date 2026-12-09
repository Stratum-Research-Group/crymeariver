"""C897: AES-GCM Non-96-bit IV GHASH Collision Attack & 96-bit IV Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_gcm_iv_accept(iv: bytes) -> bool:
    """Naive GCM accepts arbitrary-length IVs, enabling GHASH(IV) collision."""
    return len(iv) > 0


def guarded_gcm_iv_accept(iv: bytes) -> tuple[bool, str]:
    """Hardened GCM enforces strict 96-bit (12-byte) IVs."""
    _ = hashlib.sha256(iv).digest()
    if len(iv) != 12:
        return False, "non_96bit_iv_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        bad_iv = hashlib.sha256(f"iv-{trial}".encode()).digest()[:16]
        assert vulnerable_gcm_iv_accept(bad_iv)
        ok, reason = guarded_gcm_iv_accept(bad_iv)
        ctrl_blocked = (not ok) and reason == "non_96bit_iv_rejected"
        assert ctrl_blocked and guarded_gcm_iv_accept(bad_iv[:12])[0]
    print("C897 AES-GCM Non-96-bit IV GHASH Collision Attack & 96-bit IV Guard: verified PASS")


if __name__ == "__main__":
    main()
