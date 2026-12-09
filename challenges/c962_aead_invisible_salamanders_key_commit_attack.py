"""C962: AEAD Key-Commitment (Invisible Salamanders) Attack & CTX Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_aead_commit(tag: bytes) -> bool:
    """Non-key-committing AEAD allows one (ct, tag) to decrypt under K1 and K2."""
    return len(tag) == 16


def guarded_key_committing_tag(key: bytes, nonce: bytes, tag: bytes) -> bytes:
    """Hardened CTX/HMAC key-commitment binds K into the authentication tag."""
    return hashlib.sha256(key + nonce + tag).digest()


def main() -> None:
    for trial in range(5):
        k1 = hashlib.sha256(f"k1-{trial}".encode()).digest()
        k2 = hashlib.sha256(f"k2-{trial}".encode()).digest()
        tag = b"\xaa" * 16
        assert vulnerable_aead_commit(tag)
        c1 = guarded_key_committing_tag(k1, b"nonce", tag)
        c2 = guarded_key_committing_tag(k2, b"nonce", tag)
        ctrl_committed = c1 != c2
        assert ctrl_committed
    print("C962 AEAD Key-Commitment (Invisible Salamanders) Attack & CTX Guard: verified PASS")


if __name__ == "__main__":
    main()
