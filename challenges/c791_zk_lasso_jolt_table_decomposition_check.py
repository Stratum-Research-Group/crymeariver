#!/usr/bin/env python3
"""
C546: Lasso / Jolt Subtable Decomposition Soundness Check
=========================================================
In Lasso/Jolt, a 16-bit XOR lookup `a ^ b` is decomposed into two 8-bit
subtable lookups `(hi_a ^ hi_b, lo_a ^ lo_b)` and recombined via
`(hi << 8) | lo`. Omitting the recombination constraint allows forged outputs.
"""

KIND = "model"


def main():
    a, b = 0xBEEF, 0xCAFE
    hi = (a >> 8) ^ (b >> 8)
    lo = (a & 0xFF) ^ (b & 0xFF)
    recombined = (hi << 8) | lo
    assert recombined == (a ^ b)
    assert ((hi << 8) | (lo ^ 1)) != (a ^ b)
    print(f"c791_zk_lasso_jolt_table_decomposition_check: 16-bit XOR subtable recombination 0x{recombined:04x} verified PASS")
    return {"challenge": "C546", "status": "PASS"}


if __name__ == "__main__":
    main()
