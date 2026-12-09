#!/usr/bin/env python3
"""C727: STARK FRI Low-Degree Test Grinding & Query-Count Soundness."""


def fri_soundness_bits(blowup_bits: int, num_queries: int, grinding_bits: int) -> int:
    return blowup_bits * num_queries + grinding_bits


def main():
    assert fri_soundness_bits(3, 30, 16) >= 100
    assert not (fri_soundness_bits(1, 10, 0) >= 100)
    print("C727 STARK FRI Grinding: query + PoW soundness >= 100 bits PASS")


if __name__ == "__main__":
    main()
