"""C895: RSA-OAEP MGF1 Mask-Length Truncation Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_mgf1_unpad(seed: bytes, mask_len: int, expected_len: int) -> bool:
    """Naive OAEP unpad accepts truncated MGF1 mask_len < expected_len."""
    _ = hashlib.sha256(seed).digest()[:mask_len]
    return mask_len > 0


def guarded_mgf1_unpad(seed: bytes, mask_len: int, expected_len: int) -> tuple[bool, str]:
    """Hardened OAEP unpad enforces exact mask_len == expected_len."""
    _ = hashlib.sha256(seed).digest()
    if mask_len != expected_len:
        return False, "mgf1_mask_length_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        seed = hashlib.sha256(f"oaep-{trial}".encode()).digest()
        assert vulnerable_mgf1_unpad(seed, mask_len=16, expected_len=32)
        ok, reason = guarded_mgf1_unpad(seed, mask_len=16, expected_len=32)
        ctrl_blocked = (not ok) and reason == "mgf1_mask_length_mismatch"
        assert ctrl_blocked
    print("C895 RSA-OAEP MGF1 Mask-Length Truncation Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
