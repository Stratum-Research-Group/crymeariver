"""C1051: ChaCha20-Poly1305 Nonce-Reuse Keystream XOR Leak Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_chacha_reuse(ks: bytes, p1: bytes, p2: bytes) -> bytes:
    """Reusing (key, nonce) leaks p1 ^ p2 via c1 ^ c2."""
    c1 = bytes(a ^ b for a, b in zip(ks, p1, strict=True))
    c2 = bytes(a ^ b for a, b in zip(ks, p2, strict=True))
    return bytes(a ^ b for a, b in zip(c1, c2, strict=True))


def guarded_nonce_registry(nonce: bytes, seen: set[bytes]) -> tuple[bool, str]:
    """Hardened AEAD rejects any repeated (key, nonce) pair."""
    _ = hashlib.sha256(nonce).digest()
    if nonce in seen:
        return False, "chacha20_nonce_reused"
    seen.add(nonce)
    return True, "ok"


def main() -> None:
    seen: set[bytes] = set()
    for trial in range(5):
        ks = hashlib.sha256(f"cc20-{trial}".encode()).digest()[:8]
        p1, p2 = b"MSG_ONE!", b"MSG_TWO!"
        assert vulnerable_chacha_reuse(ks, p1, p2) == bytes(a ^ b for a, b in zip(p1, p2, strict=True))
        n = f"nonce-{trial}".encode()
        ok1, _ = guarded_nonce_registry(n, seen)
        ok2, reason2 = guarded_nonce_registry(n, seen)
        ctrl_blocked = ok1 and (not ok2) and reason2 == "chacha20_nonce_reused"
        assert ctrl_blocked
    print("C1051 ChaCha20-Poly1305 Nonce-Reuse Keystream XOR Leak Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
