#!/usr/bin/env python3
"""C248 [MODEL]: Recursive SNARK Verifier Public-Input Limb Overflow.

Primitive : recursive snark limb overflow
Technique : C248 [MODEL]: Recursive SNARK Verifier Public-Input Limb Overflow.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c248_recursive_snark_limb_overflow.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def verify_nonnative_limb_range(limbs: list[int], limb_bits: int = 88) -> bool:
    limit = 1 << limb_bits
    return all(0 <= x < limit for x in limbs)


def main():
    assert verify_nonnative_limb_range([1, (1 << 88) - 1, 0])
    assert not verify_nonnative_limb_range([1, 1 << 88, 0])
    print("C248 Recursive SNARK Limbs: out-of-range 88-bit limb rejected PASS")


if __name__ == "__main__":
    main()
