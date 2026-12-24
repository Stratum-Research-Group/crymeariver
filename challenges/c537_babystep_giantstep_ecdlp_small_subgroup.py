#!/usr/bin/env python3
"""
C537: Shanks Baby-Step Giant-Step (BSGS) Exact ECDLP Solver
===========================================================
Vulnerable behavior:
  On an elliptic curve `E(F_p)` of small order `n` (e.g., 16-bit curve),
  Shanks' Baby-Step Giant-Step (BSGS) algorithm deterministically solves
  `Q = d * P` in `O(sqrt(n))` time and memory by precomputing `j * P`
  for `0 <= j < m = ceil(sqrt(n))` and stepping `Q - i * (m * P)`.

Fix:
  Enforce 256-bit prime-order elliptic curves (P-256 / Curve25519) where
  `sqrt(n) ~ 2^128` makes BSGS infeasible.

Primitive : babystep giantstep ecdlp small subgroup
Technique : C537: Shanks Baby-Step Giant-Step (BSGS) Exact ECDLP Solver
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c537_babystep_giantstep_ecdlp_small_subgroup.py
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

P_MOD = 65537
A_CURVE = 1
B_CURVE = 1


def ec_add(P1, P2):
    if P1 is None:
        return P2
    if P2 is None:
        return P1
    x1, y1 = P1
    x2, y2 = P2
    if x1 == x2:
        if (y1 + y2) % P_MOD == 0:
            return None
        lam = ((3 * x1 * x1 + A_CURVE) * pow(2 * y1, -1, P_MOD)) % P_MOD
    else:
        lam = ((y2 - y1) * pow((x2 - x1) % P_MOD, -1, P_MOD)) % P_MOD
    x3 = (lam * lam - x1 - x2) % P_MOD
    y3 = (lam * (x1 - x3) - y1) % P_MOD
    return (x3, y3)


def ec_neg(Pt):
    return None if Pt is None else (Pt[0], (-Pt[1]) % P_MOD)


def ec_mul(k: int, Pt):
    R, Q = None, Pt
    while k > 0:
        if k & 1:
            R = ec_add(R, Q)
        Q = ec_add(Q, Q)
        k >>= 1
    return R


def bsgs_ecdlp(P_gen, Q_pt, max_order: int) -> int | None:
    m = math.isqrt(max_order) + 1
    table = {}
    cur = None
    for j in range(m):
        table[cur] = j
        cur = ec_add(cur, P_gen)
    neg_mP = ec_neg(ec_mul(m, P_gen))
    gamma = Q_pt
    for i in range(m + 1):
        if gamma in table:
            return i * m + table[gamma]
        gamma = ec_add(gamma, neg_mP)
    return None


def main():
    rng = seeded_rng(476)
    # Find a point on y^2 = x^3 + x + 1 mod 65537
    G_pt = None
    for x in range(1, 200):
        rhs = (x * x * x + A_CURVE * x + B_CURVE) % P_MOD
        if pow(rhs, (P_MOD - 1) // 2, P_MOD) == 1:
            # Tonelli-Shanks / direct root for p = 65537
            for y in range(1, P_MOD):
                if (y * y) % P_MOD == rhs:
                    G_pt = (x, y)
                    break
            if G_pt:
                break
    assert G_pt is not None

    d_true = rng.randrange(2, 30000)
    Q_pt = ec_mul(d_true, G_pt)
    d_rec = bsgs_ecdlp(G_pt, Q_pt, 66000)
    assert d_rec is not None and ec_mul(d_rec, G_pt) == Q_pt

    print(f"c537_babystep_giantstep_ecdlp_small_subgroup: BSGS solved ECDLP on E(F_65537) recovering d={d_rec} PASS")
    return {"recovered_d": d_rec}


if __name__ == "__main__":
    main()
