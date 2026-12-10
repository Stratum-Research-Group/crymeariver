"""C1057: Plookup duplicate table entry soundness attack.

Verifies that a Plookup table has no duplicate entries before running the
multiset grand-product check, rejecting duplicate-entry table manipulation.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def plookup_table_unique(table: list[int]) -> bool:
    return len(table) == len(set(table))


def main() -> None:
    evil_table = [0, 1, 2, 2, 4]
    for _ in range(5):
        assert not plookup_table_unique(evil_table)

    guarded_unique = plookup_table_unique([0, 1, 2, 3, 4])
    assert guarded_unique
    assert hashlib.sha256(bytes(evil_table)).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
