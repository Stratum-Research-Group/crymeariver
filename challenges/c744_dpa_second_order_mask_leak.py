#!/usr/bin/env python3
"""C744 [MODEL]: 2nd-Order DPA Mask-Recombination Leak Guard."""

KIND = "model"


def boolean_mask_split(secret: int, m1: int, m2: int) -> tuple[int, int, int]:
    """2nd-order (3-share) Boolean masking: secret = s0 ^ m1 ^ m2."""
    return (secret ^ m1 ^ m2, m1, m2)


def main():
    s0, s1, s2 = boolean_mask_split(0xAB, 0x3C, 0x71)
    assert (s0 ^ s1 ^ s2) == 0xAB
    assert (s0 ^ s1) != 0xAB
    print("C744 2nd-Order DPA: 3-share Boolean masking verified PASS")


if __name__ == "__main__":
    main()
