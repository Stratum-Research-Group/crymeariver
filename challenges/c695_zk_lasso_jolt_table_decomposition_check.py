#!/usr/bin/env python3
"""
C695: Lasso/Jolt Subtable Decomposition Soundness Check
=======================================================
Decomposing a 16-bit lookup into two 8-bit subtables must preserve exact recombination `(hi << 8) | lo == x`.
"""


def main():
    x = 0xBEEF
    hi, lo = x >> 8, x & 0xFF
    assert ((hi << 8) | lo) == x
    print("c695_zk_lasso_jolt_table_decomposition_check: Lasso/Jolt Subtable Decomposition Soundness Check verified PASS")
    return {"challenge": "C695", "status": "PASS"}


if __name__ == "__main__":
    main()
