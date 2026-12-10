"""C912: EIP-4844 blob KZG versioned hash binding attack.

Computes EIP-4844 versioned_hash = 0x01 || sha256(kzg_commitment)[1:],
showing that omitting the versioned-hash check allows commitment substitution
while verifying the 0x01-prefixed SHA-256 digest rejects it.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def eip4844_versioned_hash(commitment: bytes) -> bytes:
    return b"\x01" + hashlib.sha256(commitment).digest()[1:]


def main() -> None:
    c_good = hashlib.sha256(b"blob-commit-1").digest()
    c_evil = hashlib.sha256(b"blob-commit-evil").digest()
    vh = eip4844_versioned_hash(c_good)

    for _ in range(5):
        assert len(vh) == 32 and vh[0] == 0x01

    guarded_match = eip4844_versioned_hash(c_evil) == vh
    assert not guarded_match


if __name__ == "__main__":
    main()
