"""C898: BLAKE3/SHA-3 Domain-Separation Suffix-Extension Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_domain_hash(domain: bytes, msg: bytes) -> bytes:
    """Naive concatenation H(domain || msg) allows boundary-shift collision."""
    return hashlib.sha256(domain + msg).digest()


def guarded_domain_hash(domain: bytes, msg: bytes) -> bytes:
    """Length-prefixed domain separation prevents boundary-shift collisions."""
    return hashlib.sha256(len(domain).to_bytes(4, "big") + domain + msg).digest()


def main() -> None:
    for trial in range(5):
        suffix = f"-{trial}".encode()
        assert vulnerable_domain_hash(b"auth", b"token" + suffix) == vulnerable_domain_hash(b"authtoken", suffix)
        ctrl_isolated = guarded_domain_hash(b"auth", b"token" + suffix) != guarded_domain_hash(b"authtoken", suffix)
        assert ctrl_isolated
    print("C898 BLAKE3/SHA-3 Domain-Separation Suffix-Extension Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
