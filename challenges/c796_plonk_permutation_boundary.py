#!/usr/bin/env python3
"""C551 [MODEL]: Halo2/PlonK Permutation-Argument Grand-Product Boundary."""

KIND = "model"


def verify_grand_product(z_values: list[int], mod: int) -> bool:
    return len(z_values) >= 2 and z_values[0] % mod == 1 and z_values[-1] % mod == 1


def main():
    p = 1000003
    assert verify_grand_product([1, 42, 1], p)
    assert not verify_grand_product([1, 42, 7], p)
    print("C551 PlonK Permutation: grand-product boundary Z(0)==Z(n)==1 PASS")


if __name__ == "__main__":
    main()
