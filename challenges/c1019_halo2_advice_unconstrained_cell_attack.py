"""C1019: Halo2 Advice Column Unconstrained-Cell Padding Injection Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_halo2_region(rows: list[tuple[int, int]], active_rows: int) -> bool:
    """Checking only active_rows leaves trailing padding rows unconstrained."""
    return all(a == b for a, b in rows[:active_rows])


def guarded_halo2_region(rows: list[tuple[int, int]], selectors: list[int]) -> tuple[bool, str]:
    """Hardened Halo2 region constrains unused padding rows to zero."""
    _ = hashlib.sha256(str(rows).encode()).digest()
    for (a, b), sel in zip(rows, selectors, strict=True):
        if sel == 0 and (a != 0 or b != 0):
            return False, "unconstrained_padding_row_nonzero"
        if sel == 1 and a != b:
            return False, "active_row_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        rows = [(5, 5), (99 + trial, 0)]
        assert vulnerable_halo2_region(rows, active_rows=1)
        ok, reason = guarded_halo2_region(rows, selectors=[1, 0])
        ctrl_blocked = (not ok) and reason == "unconstrained_padding_row_nonzero"
        assert ctrl_blocked
    print("C1019 Halo2 Advice Column Unconstrained-Cell Padding Injection Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
