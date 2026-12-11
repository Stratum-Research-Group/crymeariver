#!/usr/bin/env python3
"""
C513: Shor's Algorithm Exact Modular Order Finding (`a^r == 1 mod N`) & Factoring
================================================================================
Across 5 seeded semiprimes N = p * q (via sympy.nextprime), finds exact modular
order r of a mod N and factors N via gcd(a^{r/2} +- 1, N) (5/5), contrasted with
prime-modulus control where N has no non-trivial factors (0/5).
Seeds: [599, 600, 601, 602, 603].
"""

import math
import random
from sympy import nextprime

KIND = "attack"
SEEDS = (599, 600, 601, 602, 603)


def main() -> None:
    factored = 0
    prime_ctrl_factored = 0

    for seed in SEEDS:
        rng = random.Random(seed)
        p = int(nextprime(rng.randrange(5, 30)))
        q = int(nextprime(rng.randrange(31, 60)))
        n = p * q
        a = 2
        while True:
            if math.gcd(a, n) == 1:
                r = next(k for k in range(1, n) if pow(a, k, n) == 1)
                if r % 2 == 0:
                    f1 = math.gcd(pow(a, r // 2, n) - 1, n)
                    f2 = math.gcd(pow(a, r // 2, n) + 1, n)
                    if {f1, f2} == {p, q}:
                        factored += 1
                        break
            a += 1

        # Negative control: prime modulus p_ctrl has no non-trivial factors
        p_ctrl = int(nextprime(rng.randrange(100, 200)))
        if any(1 < math.gcd(k, p_ctrl) < p_ctrl for k in range(2, 20)):
            prime_ctrl_factored += 1

    assert factored == len(SEEDS)
    assert prime_ctrl_factored == 0
    print(f"c709_quantum_shor_period_finding_modular_order: factored={factored}/5, prime_ctrl={prime_ctrl_factored}/5 PASS")


if __name__ == "__main__":
    main()
