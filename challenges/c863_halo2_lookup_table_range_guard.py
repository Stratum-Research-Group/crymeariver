#!/usr/bin/env python3
"""
C863 [MODEL]: Halo2 Lookup-Table Membership & Range-Check Guard.
Verifies every active-row witness value appears in the committed lookup table.
"""

KIND = "model"


def verify_halo2_lookup(witness_vals: list[int], table: set[int]) -> bool:
    return all(v in table for v in witness_vals)


def main() -> None:
    tbl = set(range(256))
    assert verify_halo2_lookup([0, 42, 255], tbl)
    assert not verify_halo2_lookup([0, 256, 42], tbl)
    print("C863 Halo2 Lookup-Table Range Guard: verified PASS")


if __name__ == "__main__":
    main()
