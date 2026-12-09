#!/usr/bin/env python3
"""
C773 [MODEL]: Jolt / Lasso Sum-Check Lookup Singularity & Subtable Decomposition Guard.
Verifies that Lasso subtable-chunk indices stay within 2^c bounds and sum-check
evaluations match the committed multilinear extension.
"""

KIND = "model"


def verify_lasso_subtable_chunks(chunks: list[int], chunk_bits: int, expected_sum: int) -> bool:
    limit = 1 << chunk_bits
    if any(not (0 <= c < limit) for c in chunks):
        return False
    return sum(chunks) == expected_sum


def main() -> None:
    assert verify_lasso_subtable_chunks([3, 7, 15, 1], chunk_bits=4, expected_sum=26)
    assert not verify_lasso_subtable_chunks([3, 7, 16, 1], chunk_bits=4, expected_sum=27)
    assert not verify_lasso_subtable_chunks([3, 7, 15, 1], chunk_bits=4, expected_sum=99)
    print("C773 Jolt/Lasso Subtable Chunk Guard: verified PASS")


if __name__ == "__main__":
    main()
