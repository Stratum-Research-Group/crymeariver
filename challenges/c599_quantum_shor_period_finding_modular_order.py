#!/usr/bin/env python3
"""
C599: Shor's Algorithm Exact Modular Order Finding (`a^r == 1 mod N`) & Factoring
=================================================================================
Finds the multiplicative order `r` of `a=2 mod 77` (`r=30`), computes `gcd(2^{15} +- 1, 77) = {7, 11}`, demonstrating why RSA/ECC require PQC migration.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    import math; N, a = 77, 2; r = next(k for k in range(1, N) if pow(a, k, N) == 1); p = math.gcd(pow(a, r // 2, N) - 1, N); q = math.gcd(pow(a, r // 2, N) + 1, N); assert r % 2 == 0; assert {p, q} == {7, 11}
    print("c599_quantum_shor_period_finding_modular_order: Shors Algorithm Exact Modular Order Finding (`a^r == 1 mod N`) & Factoring verified PASS")
    return {"challenge": "C599", "status": "PASS"}


if __name__ == "__main__":
    main()
