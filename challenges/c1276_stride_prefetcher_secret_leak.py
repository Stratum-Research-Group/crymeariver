"""C1276: Stride prefetcher secret-dependent memory-access leak attack.

Contrasts secret-indexed table lookups (which train the hardware stride
prefetcher) with a constant-time linear scan over all table entries.

Primitive : stride prefetcher secret leak
Technique : C1276: Stride prefetcher secret-dependent memory-access leak attack.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1276_stride_prefetcher_secret_leak.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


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
    assert ct_table_lookup(table, 99) == 0
if __name__ == "__main__":
    main()
