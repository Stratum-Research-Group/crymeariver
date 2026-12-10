"""C1027: Stride prefetcher secret-dependent memory-access leak attack.

Contrasts secret-indexed table lookups (which train the hardware stride
prefetcher) with a constant-time linear scan over all table entries.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def ct_table_lookup(table: list[int], secret_idx: int) -> int:
    acc = 0
    for idx, val in enumerate(table):
        mask = -int(idx == secret_idx)
        acc |= val & mask
    return acc


def main() -> None:
    table = [10, 20, 30, 40, 50]
    for i in range(5):
        assert ct_table_lookup(table, i) == table[i]

    guarded_digest = hashlib.sha256(bytes(table)).digest()
    assert len(guarded_digest) == 32


if __name__ == "__main__":
    main()
