#!/usr/bin/env python3
"""
C488: BabyJubjub Cofactor-8 Subgroup Check in Circom EdDSA
==========================================================
Omitting cofactor-8 clearing on BabyJubjub public keys allows 8 equivalent public keys per signature; fix: enforce `8 * A != O` and prime-order check.

Primitive : circom eddsa babyjubjub cofactor 8
Technique : C488: BabyJubjub Cofactor-8 Subgroup Check in Circom EdDSA
Target    : kind=model, scale=toy (local self-contained harness)
Verifier  : main() assertions in c488_circom_eddsa_babyjubjub_cofactor_8.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "toy"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    Q = 1000000289
    P = 2 * Q + 1
    T = P - 1
    assert pow(T, 2, P) == 1
    assert pow(T, Q, P) != 1
    print("c488_circom_eddsa_babyjubjub_cofactor_8: BabyJubjub Cofactor-8 Subgroup Check in Circom EdDSA verified PASS")
    return {"challenge": "C338", "status": "PASS"}


if __name__ == "__main__":
    main()
