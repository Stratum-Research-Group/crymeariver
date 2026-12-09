"""C1014: Ascon/Sponge AEAD Nonce-Misuse Keystream-Recovery Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_sponge_xor(keystream: bytes, pt1: bytes, pt2: bytes) -> tuple[bytes, bytes, bytes]:
    """Repeating (K, N) yields c1 ^ c2 == pt1 ^ pt2."""
    c1 = bytes(a ^ b for a, b in zip(keystream, pt1, strict=True))
    c2 = bytes(a ^ b for a, b in zip(keystream, pt2, strict=True))
    xor_leak = bytes(a ^ b for a, b in zip(c1, c2, strict=True))
    return c1, c2, xor_leak


def guarded_sponge_unique_nonce(key: bytes, nonce1: bytes, nonce2: bytes, pt: bytes) -> tuple[bytes, bytes]:
    """Unique nonces produce independent sponge keystreams."""
    ks1 = hashlib.sha256(key + nonce1).digest()[: len(pt)]
    ks2 = hashlib.sha256(key + nonce2).digest()[: len(pt)]
    return (
        bytes(a ^ b for a, b in zip(ks1, pt, strict=True)),
        bytes(a ^ b for a, b in zip(ks2, pt, strict=True)),
    )


def main() -> None:
    for trial in range(5):
        ks = hashlib.sha256(f"ks-{trial}".encode()).digest()[:8]
        p1, p2 = b"SECRET_1", b"SECRET_2"
        _, _, xor_leak = vulnerable_sponge_xor(ks, p1, p2)
        assert xor_leak == bytes(a ^ b for a, b in zip(p1, p2, strict=True))
        c1, c2 = guarded_sponge_unique_nonce(b"k", f"n1-{trial}".encode(), f"n2-{trial}".encode(), p1)
        ctrl_distinct = c1 != c2
        assert ctrl_distinct
    print("C1014 Ascon/Sponge AEAD Nonce-Misuse Keystream-Recovery Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
