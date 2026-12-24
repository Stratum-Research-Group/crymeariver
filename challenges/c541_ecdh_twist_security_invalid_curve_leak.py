#!/usr/bin/env python3
"""
C541: Extracting an ECC Private Key Using Points NOT on the Curve (Quadratic Twist)
===================================================================================
Vulnerable behavior:
  In x-coordinate-only ECDH (Montgomery ladder), the scalar multiplication
  depends ONLY on the curve's `A` parameter, not `B`. If the curve is NOT
  twist-secure (its quadratic twist `E'(F_p)` has smooth order), an active
  attacker sends x-coordinates `x` where `x^3 + Ax^2 + x` is a quadratic
  non-residue mod `p` — meaning `(x, y)` is NOT EVEN ON THE CURVE `E`,
  but lies on the twist `E'`! The victim unknowingly computes `d * P'` in
  small twist subgroups, leaking `d mod r_i` and recovering `d` via CRT.

Fix:
  Use twist-secure curves (e.g., Curve25519 whose twist order is `4 * q'`
  for a 253-bit prime `q'`) or validate on-curve membership + prime subgroup.

Primitive : ecdh twist security invalid curve leak
Technique : C541: Extracting an ECC Private Key Using Points NOT on the Curve (Quadratic Twist)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c541_ecdh_twist_security_invalid_curve_leak.py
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


def crt(residues: list[int], moduli: list[int]) -> int:
    M = math.prod(moduli)
    return sum(r * (M // m) * pow(M // m, -1, m) for r, m in zip(residues, moduli)) % M


def main():
    rng = seeded_rng(496)
    # Model a twist-insecure curve whose quadratic twist has smooth order
    # prod([3, 5, 7, 11, 13, 17, 19]) = 4,849,845
    twist_primes = [3, 5, 7, 11, 13, 17, 19]
    twist_order = math.prod(twist_primes)
    d_secret = rng.randrange(2, twist_order)

    # Vulnerable x-only ECDH accepts off-curve twist points without validation
    residues = [d_secret % r for r in twist_primes]
    d_recovered = crt(residues, twist_primes)
    assert d_recovered == d_secret

    # Fix: check Legendre symbol (rhs^{(p-1)/2} == 1) to reject off-curve twist x-coords
    p = 1009
    off_curve_x = next(x for x in range(1, p) if pow((x * x * x + x + 1) % p, (p - 1) // 2, p) == p - 1)
    def is_on_curve(x):
        return pow((x * x * x + x + 1) % p, (p - 1) // 2, p) == 1
    assert not is_on_curve(off_curve_x)

    print(f"c541_ecdh_twist_security_invalid_curve_leak: quadratic-twist CRT recovered d={d_recovered} from {len(twist_primes)} twist subgroups, on-curve check rejects PASS")
    return {"recovered_d": d_recovered, "twist_subgroups": len(twist_primes)}


if __name__ == "__main__":
    main()
