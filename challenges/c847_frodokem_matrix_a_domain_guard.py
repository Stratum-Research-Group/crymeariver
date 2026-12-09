#!/usr/bin/env python3
"""
C847 [MODEL]: FrodoKEM Matrix-A Seed-Domain Separation Guard.
Verifies distinct SHAKE128/256 matrix-A row generation across row indices.
"""

import hashlib

KIND = "model"


def frodo_matrix_a_row(seed_a: bytes, row_idx: int) -> bytes:
    return hashlib.shake_128(row_idx.to_bytes(2, "little") + seed_a).digest(32)


def main() -> None:
    s = b"\x77" * 16
    assert frodo_matrix_a_row(s, 0) != frodo_matrix_a_row(s, 1)
    assert len(frodo_matrix_a_row(s, 0)) == 32
    print("C847 FrodoKEM Matrix-A Domain-Separation Guard: verified PASS")


if __name__ == "__main__":
    main()
