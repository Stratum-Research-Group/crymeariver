#!/usr/bin/env python3
"""
C547: PLONK Copy-Constraint Permutation Grand-Product Soundness
===============================================================
PLONK enforces wire copy constraints via a grand product `Z(w^n) == 1` over
ratio terms `(w_i + beta*i + gamma) / (w_i + beta*sigma(i) + gamma)`. Swapping
a wire value breaks the grand product (`Z != 1`).
"""

KIND = "model"


def grand_product(wires: list[int], sigma: list[int], beta: int, gamma: int, p: int) -> int:
    acc = 1
    for i, w in enumerate(wires):
        num = (w + beta * i + gamma) % p
        den = (w + beta * sigma[i] + gamma) % p
        acc = (acc * num * pow(den, -1, p)) % p
    return acc


def main():
    p, beta, gamma = 10007, 13, 29
    # Copy constraint: wire 0 == wire 2 (sigma swaps 0 <-> 2)
    sigma = [2, 1, 0]
    assert grand_product([42, 99, 42], sigma, beta, gamma, p) == 1
    assert grand_product([42, 99, 43], sigma, beta, gamma, p) != 1
    print("c547_zk_plonk_permutation_grand_product_check: valid copy-constraint Z==1; violated wire yields Z!=1 PASS")
    return {"challenge": "C547", "status": "PASS"}


if __name__ == "__main__":
    main()
