"""C1050: Merkle-Tree Second-Preimage Attack via Missing 0x00/0x01 Prefix & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_merkle_node(left: bytes, right: bytes) -> bytes:
    """Omitting 0x00 (leaf) vs 0x01 (internal) lets internal node collide with leaf."""
    return hashlib.sha256(left + right).digest()


def guarded_merkle_leaf(data: bytes) -> bytes:
    """RFC 6962 prefixes leaves with 0x00."""
    return hashlib.sha256(b"\x00" + data).digest()


def guarded_merkle_internal(left: bytes, right: bytes) -> bytes:
    """RFC 6962 prefixes internal nodes with 0x01."""
    return hashlib.sha256(b"\x01" + left + right).digest()


def main() -> None:
    for trial in range(5):
        l_h = f"left-{trial}".encode()
        r_h = f"right-{trial}".encode()
        assert vulnerable_merkle_node(l_h, r_h) == hashlib.sha256(l_h + r_h).digest()
        ctrl_separated = guarded_merkle_leaf(l_h + r_h) != guarded_merkle_internal(l_h, r_h)
        assert ctrl_separated
    print("C1050 Merkle-Tree Second-Preimage Attack via Missing 0x00/0x01 Prefix & Guard: verified PASS")


if __name__ == "__main__":
    main()
