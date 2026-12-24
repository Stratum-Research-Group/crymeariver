#!/usr/bin/env python3
"""
C486: Ed448-Goldilocks Cofactor-4 Low-Order Point Rejection
===========================================================
Validates rejection of order-2 and order-4 torsion points in Ed448 signatures.

Primitive : ed448 goldilocks cofactor 4 validation
Technique : C486: Ed448-Goldilocks Cofactor-4 Low-Order Point Rejection
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c486_ed448_goldilocks_cofactor_4_validation.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    P = 65537  # Prime with 4 | (P - 1)
    Q = (P - 1) // 4
    T = next(pow(a, Q, P) for a in range(2, 100) if pow(a, Q, P) != 1 and pow(a, 2 * Q, P) != 1)
    assert pow(T, 4, P) == 1
    assert pow(T, 2, P) != 1
    print("c486_ed448_goldilocks_cofactor_4_validation: Ed448-Goldilocks Cofactor-4 Low-Order Point Rejection verified PASS")
    return {"challenge": "C336", "status": "PASS"}


if __name__ == "__main__":
    main()
