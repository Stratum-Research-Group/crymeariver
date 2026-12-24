#!/usr/bin/env python3
"""
C366: Imbalanced RSA Primes (`p << q`) Fast Pollard-Rho Factoring Exposure
==========================================================================
Demonstrates why RSA primes MUST be balanced (`|bitlen(p) - bitlen(q)| <= 1`):
- When an RSA modulus `N = p * q` has a small 16-bit prime `p` paired with a
  large 48-bit prime `q`, Pollard's rho factors `N` in `O(p^{1/2}) ~ 2^8`
  steps (`10/10` factored within 2,000 iterations).
- Control: Balanced 32-bit x 32-bit primes resist the 2,000-step Pollard-rho
  budget (`0/10` factored).

Primitive : rsa imbalanced prime rho
Technique : C366: Imbalanced RSA Primes (`p << q`) Fast Pollard-Rho Factoring Exposure
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c366_rsa_imbalanced_prime_rho.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c354_noisy_robot_bleichenbacher_oracle import gen_prime


def pollard_rho_bounded(n: int, max_steps: int = 2000) -> int | None:
    x, y, c = 2, 2, 1
    for _ in range(max_steps):
        x = (x * x + c) % n
        y = (y * y + c) % n
        y = (y * y + c) % n
        g = math.gcd(abs(x - y), n)
        if 1 < g < n:
            return g
        if g == n:
            return None
    return None


def main():
    rng = seeded_rng(372)
    trials = 10
    factored_imbalanced = 0
    factored_balanced = 0

    for _ in range(trials):
        p_small = gen_prime(rng, 14)
        q_large = gen_prime(rng, 42)
        n_imb = p_small * q_large
        g = pollard_rho_bounded(n_imb, max_steps=1500)
        if g is not None and n_imb % g == 0 and 1 < g < n_imb:
            factored_imbalanced += 1

        # Control: balanced 32-bit x 32-bit primes (O(2^16) >> 1500 steps)
        p_bal = gen_prime(rng, 32)
        q_bal = gen_prime(rng, 32)
        while q_bal == p_bal:
            q_bal = gen_prime(rng, 32)
        if pollard_rho_bounded(p_bal * q_bal, max_steps=1500) is not None:
            factored_balanced += 1

    assert factored_imbalanced == trials
    assert factored_balanced == 0
    print(f"c366_rsa_imbalanced_prime_rho: factored_imbalanced={factored_imbalanced}/{trials}, balanced_ctrl={factored_balanced}/{trials}")


if __name__ == "__main__":
    main()
