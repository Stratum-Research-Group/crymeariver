#!/usr/bin/env python3
"""C710: ML-DSA / Dilithium Rejection-Sampling Loop Count Leakage."""


def check_norm_bound(z_inf_norm: int, gamma1: int, beta: int) -> bool:
    """Rejection sampling accepts iff ||z||_inf < gamma1 - beta."""
    return z_inf_norm < (gamma1 - beta)


def main():
    gamma1, beta = 1 << 17, 78
    assert check_norm_bound(gamma1 - beta - 1, gamma1, beta)
    assert not check_norm_bound(gamma1 - beta, gamma1, beta)
    print("C710 ML-DSA Rejection Sampling: norm bound ||z||_inf < gamma1 - beta PASS")


if __name__ == "__main__":
    main()
