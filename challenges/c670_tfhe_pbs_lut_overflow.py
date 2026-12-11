#!/usr/bin/env python3
"""C474 [MODEL]: TFHE Programmable-Bootstrapping LUT Overflow Guard."""

KIND = "model"


def verify_pbs_lut_index(idx: int, lut_size: int = 16) -> bool:
    return 0 <= idx < lut_size


def main():
    assert verify_pbs_lut_index(15, 16)
    assert not verify_pbs_lut_index(16, 16)
    print("C474 TFHE PBS LUT: out-of-bounds LUT index rejected PASS")


if __name__ == "__main__":
    main()
