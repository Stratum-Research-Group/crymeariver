#!/usr/bin/env python3
"""C741: EM/RF Template Attack on ECC Scalar-Mul (Randomized Point Blinding)."""


def blind_scalar(k: int, r: int, order: int) -> int:
    """Scalar randomization k' = k + r * order hides Hamming weight in EM traces."""
    return k + r * order


def main():
    order = 1000003
    k = 42
    k1 = blind_scalar(k, 7, order)
    k2 = blind_scalar(k, 13, order)
    assert k1 % order == k and k2 % order == k and k1 != k2
    print("C741 ECC EM Template: randomized scalar blinding PASS")


if __name__ == "__main__":
    main()
