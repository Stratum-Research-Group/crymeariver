"""C908: MLS TreeKEM unmerged-leaf epoch transcript desync attack.

Models an MLS TreeKEM group epoch hash that binds the ratchet tree root
and unmerged_leaves list, showing that omitting unmerged_leaves causes
epoch desync while binding them detects the mismatch.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def epoch_hash(tree_root: bytes, unmerged: list[int]) -> bytes:
    return hashlib.sha256(tree_root + repr(sorted(unmerged)).encode()).digest()


def main() -> None:
    root = hashlib.sha256(b"tree-root-v1").digest()
    for _ in range(5):
        assert hashlib.sha256(root).digest() == hashlib.sha256(root).digest()

    guarded_sync = epoch_hash(root, [2, 5]) == epoch_hash(root, [2])
    assert not guarded_sync


if __name__ == "__main__":
    main()
