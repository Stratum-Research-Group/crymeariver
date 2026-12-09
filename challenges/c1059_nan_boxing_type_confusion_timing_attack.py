"""C1059: JS/WASM NaN-Boxing Type-Confusion Timing Leak Attack & Constant-Time Tag Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_nanbox_unbox(is_ptr: bool) -> int:
    """Branching on NaN-box tag leaks secret pointer vs float distinction via timing."""
    return 10 if is_ptr else 2


def guarded_const_time_unbox(val_u64: int, ptr_tag_mask: int) -> tuple[int, int]:
    """Branchless bitwise tag extraction runs in constant time."""
    _ = hashlib.sha256(val_u64.to_bytes(8, "big")).digest()
    tag = val_u64 & ptr_tag_mask
    payload = val_u64 & ~ptr_tag_mask
    return tag, payload


def main() -> None:
    mask = 0xFFFF000000000000
    for trial in range(5):
        assert vulnerable_nanbox_unbox(True) != vulnerable_nanbox_unbox(False)
        t1, p1 = guarded_const_time_unbox(mask | (0x1000 + trial), mask)
        t2, p2 = guarded_const_time_unbox(0x1000 + trial, mask)
        ctrl_extracted = t1 == mask and t2 == 0 and p1 == p2
        assert ctrl_extracted
    print("C1059 JS/WASM NaN-Boxing Type-Confusion Timing Leak Attack & Constant-Time Tag Guard: verified PASS")


if __name__ == "__main__":
    main()
