#!/usr/bin/env python3
"""C1192 [MODEL]: Cache-Bank Conflict / PortSmash SMT Port-Contention Guard.

Primitive : portsmash cache bank conflict
Technique : C1192 [MODEL]: Cache-Bank Conflict / PortSmash SMT Port-Contention Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1192_portsmash_cache_bank_conflict.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def ct_table_scan(table: list[int], secret_idx: int) -> int:
    """Full-table constant-time scan avoids secret-dependent cache-bank access."""
    acc = 0
    for i, val in enumerate(table):
        mask = -int(i == secret_idx)
        acc |= val & mask
    return acc


def main():
    tbl = [0xAA, 0xBB, 0xCC, 0xDD]
    assert ct_table_scan(tbl, 2) == 0xCC
    assert ct_table_scan(tbl, 99) == 0
    assert ct_table_scan(tbl, 99) != 0xCC
    print("C1192 PortSmash/Cache-Bank: full-table CT scan PASS")


if __name__ == "__main__":
    main()
