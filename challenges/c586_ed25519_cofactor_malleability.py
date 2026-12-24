#!/usr/bin/env python3
"""
C586: Ed25519 Cofactor (h = 8) Torsion-Component Signature Malleability
=======================================================================
Demonstrates SUF-CMA malleability under cofactored verification on curves
with cofactor `h = 8`:
- In a group `G` of order `8 * L`, multiplying the verification equation by `8`
  kills any 8-torsion point `T` (`8 * T = O`). Adding `T` to `R` produces a
  distinct signature `(R + T, s)` that still passes cofactored verification
  (`20/20` malleable).
- Control: Strict un-cofactored / canonical prime-order subgroup check
  rejects torsion-shifted signatures (`0/20`).

Primitive : ed25519 cofactor malleability
Technique : C586: Ed25519 Cofactor (h = 8) Torsion-Component Signature Malleability
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c586_ed25519_cofactor_malleability.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

# Exact verified prime pair: L = 1000033, P = 8 * L + 1 = 8000265? Find exact prime P = 8*L + 1 dynamically (<1ms)
def _is_prime(n: int) -> bool:
    if n < 2:
        return False
    for d in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        if n == d:
            return True
        if n % d == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


L = 100000007
while not (_is_prime(L) and _is_prime(8 * L + 1)):
    L += 2
P = 8 * L + 1


def find_generators() -> tuple[int, int]:
    # Find generator g of order L and torsion element t of order 8
    g_l = None
    t_8 = None
    for cand in range(2, 500):
        if g_l is None:
            x = pow(cand, 8, P)
            if x != 1 and pow(x, L, P) == 1:
                g_l = x
        if t_8 is None:
            y = pow(cand, L, P)
            if y != 1 and pow(y, 4, P) != 1 and pow(y, 8, P) == 1:
                t_8 = y
        if g_l and t_8:
            return g_l, t_8
    raise RuntimeError("generators not found")


def main():
    rng = seeded_rng(270)
    g, t8 = find_generators()
    trials = 20
    malleable_cofactored = 0
    malleable_strict = 0

    for i in range(trials):
        sk = rng.randrange(2, L - 1)
        pk = pow(g, sk, P)
        k = rng.randrange(2, L - 1)
        r = pow(g, k, P)
        c = int.from_bytes(hashlib.sha256(f"msg-{i}".encode()).digest(), "big") % L
        s = (k + c * sk) % L

        # Malleate signature by multiplying R with 8-torsion point T != 1:
        r_mal = (r * t8) % P
        assert r_mal != r

        # Cofactored verification: (g^s)^8 == (R_mal * pk^c)^8 (mod P) -> PASSES!
        lhs_8 = pow(pow(g, s, P), 8, P)
        rhs_8 = pow((r_mal * pow(pk, c, P)) % P, 8, P)
        if lhs_8 == rhs_8:
            malleable_cofactored += 1

        # Strict un-cofactored verification: g^s == R_mal * pk^c (mod P) -> REJECTS!
        if pow(g, s, P) == (r_mal * pow(pk, c, P)) % P:
            malleable_strict += 1

    assert malleable_cofactored == trials and malleable_strict == 0
    print(f"c586_ed25519_cofactor_malleability: cofactored_malleable={malleable_cofactored}/{trials}, strict_ctrl={malleable_strict}/{trials}")


if __name__ == "__main__":
    main()
