"""C894: X25519 Small-Order All-Zero Shared-Secret Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_x25519_accept(shared_secret: bytes) -> bool:
    """Naive X25519 accepts all-zero shared secret from small-order peer key."""
    return len(shared_secret) == 32


def guarded_x25519_accept(shared_secret: bytes) -> tuple[bool, str]:
    """RFC 7748 contributory-behavior check rejects all-zero shared secret."""
    if len(shared_secret) != 32 or shared_secret == b"\x00" * 32:
        return False, "all_zero_shared_secret_rejected"
    return True, "ok"


def main() -> None:
    zero_ss = b"\x00" * 32
    for trial in range(5):
        valid_ss = hashlib.sha256(f"x25519-{trial}".encode()).digest()
        assert vulnerable_x25519_accept(zero_ss)
        ok, reason = guarded_x25519_accept(zero_ss)
        ctrl_blocked = (not ok) and reason == "all_zero_shared_secret_rejected"
        assert ctrl_blocked and guarded_x25519_accept(valid_ss)[0]
    print("C894 X25519 Small-Order All-Zero Shared-Secret Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
