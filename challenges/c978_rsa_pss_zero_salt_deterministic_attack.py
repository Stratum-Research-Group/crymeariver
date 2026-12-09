"""C978: RSA-PSS Salt-Length 0 Deterministic-Signing Attack & Minimum-Salt Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_pss_encode(msg: bytes, salt: bytes) -> bytes:
    """With saltLen=0, PSS becomes deterministic and leaks identical-message collisions."""
    return hashlib.sha256(msg + salt).digest()


def guarded_pss_encode(msg: bytes, salt: bytes, min_salt_len: int = 32) -> tuple[bool, bytes]:
    """Hardened PSS requires salt_len >= hash_len (32 bytes for SHA-256)."""
    if len(salt) < min_salt_len:
        return False, b""
    return True, hashlib.sha256(msg + salt).digest()


def main() -> None:
    for trial in range(5):
        m = f"msg-{trial}".encode()
        assert vulnerable_pss_encode(m, b"") == vulnerable_pss_encode(m, b"")
        ok_zero, _ = guarded_pss_encode(m, b"", min_salt_len=32)
        ok_good, _ = guarded_pss_encode(m, b"\xaa" * 32, min_salt_len=32)
        ctrl_blocked = (not ok_zero) and ok_good
        assert ctrl_blocked
    print("C978 RSA-PSS Salt-Length 0 Deterministic-Signing Attack & Minimum-Salt Guard: verified PASS")


if __name__ == "__main__":
    main()
