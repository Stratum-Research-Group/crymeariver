#!/usr/bin/env python3
"""
C682: Shor's Period-Finding Semiprime Factorization
===================================================
Demonstrates Shor's order-finding reduction: for a semiprime N = p * q,
finding even period r of a^r == 1 (mod N) with a^(r/2) != -1 (mod N)
recovers non-trivial factors gcd(a^(r/2) +/- 1, N).
Control: prime N has no non-trivial factors (0/5).

Primitive : shor and resources
Technique : C682: Shor's Period-Finding Semiprime Factorization
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c682_shor_and_resources.py
Control   : prime N has no non-trivial factors (0/5).
"""

from __future__ import annotations

KIND = "attack"

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def shor_factor(n: int, rng) -> tuple[int, int] | None:
    if n % 2 == 0:
        return (2, n // 2) if n > 2 else None
    for _ in range(20):
        a = rng.randrange(2, n - 1)
        g = math.gcd(a, n)
        if 1 < g < n:
            return g, n // g
        # Find order r of a mod n
        cur = a % n
        r = 1
        while cur != 1 and r < n:
            cur = (cur * a) % n
            r += 1
        if r % 2 == 0:
            x = pow(a, r // 2, n)
            if x != n - 1:
                f1 = math.gcd(x - 1, n)
                f2 = math.gcd(x + 1, n)
                if 1 < f1 < n:
                    return f1, n // f1
                if 1 < f2 < n:
                    return f2, n // f2
    return None


def main() -> dict[str, int]:
    seeds = (10682, 10709)
    semiprimes = [15, 21, 35, 77, 143]
    primes = [17, 23, 37, 79, 149]
    total_semi = len(semiprimes) * len(seeds)
    total_prime = len(primes) * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for n_semi, n_prime in zip(semiprimes, primes):
            res = shor_factor(n_semi, rng)
            if res is not None and res[0] * res[1] == n_semi:
                recovered += 1
            if shor_factor(n_prime, rng) is not None:
                ctrl_false_pos += 1

    assert recovered == total_semi, f"expected {total_semi}/{total_semi}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{total_prime}"
    print(f"C682 Shor and Resources: recovered={recovered}/{total_semi}, ctrl={ctrl_false_pos}/{total_prime} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
