#!/usr/bin/env python3
"""
C775 [MODEL]: UltraHonk / Barretenberg Permutation Grand-Product Boundary Guard.
Verifies that the grand-product accumulator Z(X) starts at Z(0) == 1 and
returns to Z(n) == 1 mod p across all permutation cycles.
"""

KIND = "model"
P = 2147483647


def verify_ultrahonk_perm(z_evals: list[int]) -> bool:
    return len(z_evals) >= 2 and (z_evals[0] % P) == 1 and (z_evals[-1] % P) == 1


def main() -> None:
    assert verify_ultrahonk_perm([1, 42, 99, 1])
    assert not verify_ultrahonk_perm([0, 42, 99, 1])
    assert not verify_ultrahonk_perm([1, 42, 99, 2])
    print("C775 UltraHonk Permutation Boundary Guard: verified PASS")


if __name__ == "__main__":
    main()
