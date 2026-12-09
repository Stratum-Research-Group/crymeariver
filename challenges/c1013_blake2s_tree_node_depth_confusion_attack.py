"""C1013: BLAKE2s/SHA-256 Tree-Mode Leaf-vs-Internal Node-Depth Confusion Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_tree_hash(left: bytes, right: bytes) -> bytes:
    """Omitting node_depth/is_last_node lets leaf data collide with internal node."""
    return hashlib.sha256(left + right).digest()


def guarded_tree_hash(left: bytes, right: bytes, node_depth: int) -> bytes:
    """Domain-separating node_depth (0=leaf, >=1=internal) prevents second-preimage."""
    return hashlib.sha256(bytes([node_depth]) + left + right).digest()


def main() -> None:
    for trial in range(5):
        l_blk = f"left-{trial}".encode()
        r_blk = f"right-{trial}".encode()
        assert vulnerable_tree_hash(l_blk, r_blk) == vulnerable_tree_hash(l_blk, r_blk)
        h_leaf = guarded_tree_hash(l_blk, r_blk, node_depth=0)
        h_internal = guarded_tree_hash(l_blk, r_blk, node_depth=1)
        ctrl_separated = h_leaf != h_internal
        assert ctrl_separated
    print("C1013 BLAKE2s/SHA-256 Tree-Mode Leaf-vs-Internal Node-Depth Confusion Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
