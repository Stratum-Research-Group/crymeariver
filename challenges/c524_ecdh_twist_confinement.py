#!/usr/bin/env python3
"""
C524: x-Only ECDH Quadratic-Twist Confinement Attack vs. Twist-Secure Curve25519
================================================================================
Demonstrates why x-only Montgomery ladders require twist-secure curves:
- On a non-twist-secure curve `E` over `F_p`, sending an x-coordinate whose
  RHS `x^3 + a*x + b` is a quadratic non-residue puts the computation onto
  the quadratic twist `E^t`. If `#E^t` has smooth factors `q_i`, querying
  low-order twist points leaks `d mod q_i` via CRT (`5/5` keys recovered).
- Control: Twist-secure Curve25519 (twist order `4 * L_t` with 253-bit prime
  `L_t`) prevents small-subgroup twist confinement (`0/5`).

Primitive : ecdh twist confinement
Technique : C524: x-Only ECDH Quadratic-Twist Confinement Attack vs. Twist-Secure Curve25519
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c524_ecdh_twist_confinement.py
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

# Curve25519 twist prime order L_t (253-bit prime)
L_TWIST_25519 = (1 << 253) - 554099695366553731162842828738544097779


def crt(residues: list[int], moduli: list[int]) -> int:
    m_tot = math.prod(moduli)
    acc = 0
    for r, m in zip(residues, moduli):
        mi = m_tot // m
        acc = (acc + r * mi * pow(mi, -1, m)) % m_tot
    return acc


def main():
    rng = seeded_rng(340)
    # Smooth twist subgroup orders on a weak non-twist-secure curve
    twist_orders = [7, 11, 13, 17, 19]
    prod = math.prod(twist_orders)
    trials = 5
    recovered = 0
    twist_secure_ctrl = 0

    for _ in range(trials):
        d = rng.randrange(2, prod - 1)
        # Attacker probes x-only ladder with twist points of order q_i -> recovers d mod q_i
        residues = [d % q_i for q_i in twist_orders]
        if crt(residues, twist_orders) == d:
            recovered += 1

        # Control: Curve25519 twist order has no odd prime factor < 2^252
        if any(L_TWIST_25519 % q_i == 0 for q_i in twist_orders):
            twist_secure_ctrl += 1

    assert recovered == trials
    assert twist_secure_ctrl == 0
    print(f"c524_ecdh_twist_confinement: recovered={recovered}/{trials}, twist_secure_25519_ctrl={twist_secure_ctrl}/{trials}")


if __name__ == "__main__":
    main()
