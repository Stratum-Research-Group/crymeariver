"""C1013: BLAKE2s tree-hashing node_depth/node_offset confusion attack.

Uses hashlib.blake2s tree parameters (node_depth, node_offset) to show
that binding tree position separates leaf and internal-node digests.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def main() -> None:
    data = b"blake2s-tree-node-payload"
    d_plain_1 = hashlib.blake2s(data).digest()
    d_plain_2 = hashlib.blake2s(data).digest()
    for _ in range(5):
        assert d_plain_1 == d_plain_2

    leaf = hashlib.blake2s(data, fanout=2, depth=2, leaf_size=64, node_depth=0, node_offset=0).digest()
    parent = hashlib.blake2s(data, fanout=2, depth=2, leaf_size=64, node_depth=1, node_offset=0).digest()
    guarded_separated = leaf != parent
    assert guarded_separated


if __name__ == "__main__":
    main()
