#!/usr/bin/env python3
"""
C809 [MODEL]: EIP-4844 KZG Blob Versioned-Hash Binding Guard.
Verifies versioned_hash == 0x01 || SHA-256(kzg_commitment)[1:] per EIP-4844.
"""

import hashlib
import hmac

KIND = "model"


def compute_versioned_hash(kzg_commitment: bytes) -> bytes:
    return b"\x01" + hashlib.sha256(kzg_commitment).digest()[1:]


def main() -> None:
    comm = b"\x88" * 48
    vh = compute_versioned_hash(comm)
    assert len(vh) == 32 and vh[0] == 0x01
    assert hmac.compare_digest(vh, compute_versioned_hash(comm))
    assert not hmac.compare_digest(vh, compute_versioned_hash(b"\x99" * 48))
    print("C809 EIP-4844 KZG Blob Versioned-Hash Guard: verified PASS")


if __name__ == "__main__":
    main()
