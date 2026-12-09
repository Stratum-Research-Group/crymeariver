"""C908: MLS TreeKEM Unmerged-Leaf Epoch Desync Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_mls_commit(epoch: int, tree_hash: bytes) -> bool:
    """Naive MLS commit ignores unmerged_leaves parent-hash verification."""
    _ = (epoch, hashlib.sha256(tree_hash).digest())
    return True


def guarded_mls_commit(
    epoch: int, expected_epoch: int, parent_hash_ok: bool, confirmation_tag_ok: bool
) -> tuple[bool, str]:
    """RFC 9420 MLS commit enforces epoch match, parent_hash, and confirmation_tag."""
    if epoch != expected_epoch or not parent_hash_ok or not confirmation_tag_ok:
        return False, "mls_epoch_desync_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        th = hashlib.sha256(f"tree-{trial}".encode()).digest()
        assert vulnerable_mls_commit(epoch=trial, tree_hash=th)
        ok, reason = guarded_mls_commit(
            epoch=trial, expected_epoch=trial, parent_hash_ok=False, confirmation_tag_ok=True
        )
        ctrl_blocked = (not ok) and reason == "mls_epoch_desync_rejected"
        assert ctrl_blocked
    print("C908 MLS TreeKEM Unmerged-Leaf Epoch Desync Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
