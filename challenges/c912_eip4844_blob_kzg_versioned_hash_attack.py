"""C912: EIP-4844 Blob-KZG Versioned-Hash Mismatch Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_blob_verify(commitment: bytes, versioned_hash: bytes) -> bool:
    """Naive verifier checks only length of versioned_hash, not sha256(commitment)."""
    _ = commitment
    return len(versioned_hash) == 32


def guarded_blob_verify(commitment: bytes, versioned_hash: bytes) -> tuple[bool, str]:
    """EIP-4844 enforces versioned_hash == 0x01 || sha256(commitment)[1:]."""
    expected = b"\x01" + hashlib.sha256(commitment).digest()[1:]
    if versioned_hash != expected:
        return False, "eip4844_versioned_hash_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        comm = f"kzg-comm-{trial}".encode()
        evil_hash = b"\x01" + b"\xff" * 31
        assert vulnerable_blob_verify(comm, evil_hash)
        ok, reason = guarded_blob_verify(comm, evil_hash)
        ctrl_blocked = (not ok) and reason == "eip4844_versioned_hash_mismatch"
        assert ctrl_blocked
    print("C912 EIP-4844 Blob-KZG Versioned-Hash Mismatch Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
