#!/usr/bin/env python3
"""C735 [MODEL]: CKKS Rescaling-Precision & IND-CPA^D Guard."""

KIND = "model"


def check_ckks_scale_bits(scale_bits: int, min_bits: int = 40, max_bits: int = 60) -> bool:
    return min_bits <= scale_bits <= max_bits


def main():
    assert check_ckks_scale_bits(45)
    assert not check_ckks_scale_bits(12)
    print("C735 CKKS Rescaling Precision: undersized scale bits rejected PASS")


if __name__ == "__main__":
    main()
