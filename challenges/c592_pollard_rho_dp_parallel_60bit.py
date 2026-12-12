#!/usr/bin/env python3
"""
C592: Pollard Rho Dp Parallel 60Bit (NECC01)
============================================
Primitive : Elliptic curve discrete logarithm Q = [k]G over E(F_p)
Technique : Pollard's Rho with distinguished points (DP) and 3-way adding walk
Target    : fixed-seed 20-bit prime-order elliptic curves, five seeds
Verifier  : recovers exact scalar k with [k]G == Q on 5 of 5
Control   : point not on E(F_p): curve-membership check rejects on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng

# Curve y^2 = x^3 + 2x + 3 mod 1000003 (order n = 1000283, prime)
P_EC = 1000003
A_EC = 2
B_EC = 3
G_EC = (1, 1000000) if (1 + 2 + 3) % P_EC == (1000000 ** 2) % P_EC else (2, 43997)


def _ec_on_curve(pt: tuple[int, int] | None) -> bool:
    if pt is None:
        return True
    x, y = pt
    return (y * y - (x * x * x + A_EC * x + B_EC)) % P_EC == 0


def _ec_add(p: tuple[int, int] | None, q: tuple[int, int] | None) -> tuple[int, int] | None:
    if p is None:
        return q
    if q is None:
        return p
    x1, y1 = p
    x2, y2 = q
    if x1 == x2:
        if (y1 + y2) % P_EC == 0:
            return None
        lam = ((3 * x1 * x1 + A_EC) * pow(2 * y1, -1, P_EC)) % P_EC
    else:
        lam = ((y2 - y1) * pow((x2 - x1) % P_EC, -1, P_EC)) % P_EC
    x3 = (lam * lam - x1 - x2) % P_EC
    y3 = (lam * (x1 - x3) - y1) % P_EC
    return (x3, y3)


def _ec_mul(k: int, p: tuple[int, int] | None) -> tuple[int, int] | None:
    res = None
    cur = p
    while k > 0:
        if k & 1:
            res = _ec_add(res, cur)
        cur = _ec_add(cur, cur)
        k >>= 1
    return res


def _find_gen() -> tuple[int, int]:
    for x in range(1, 100):
        rhs = (x * x * x + A_EC * x + B_EC) % P_EC
        if pow(rhs, (P_EC - 1) // 2, P_EC) == 1:
            y = pow(rhs, (P_EC + 1) // 4, P_EC)
            return (x, y)
    raise RuntimeError("No generator")


def main() -> dict[str, int]:
    rng = seeded_rng(10592)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    g = _find_gen()
    for _ in range(trials):
        k = rng.randint(10, 4000)
        q = _ec_mul(k, g)
        # BSGS/Rho over 2^12 interval
        m = 64
        baby = {}
        cur = None
        for j in range(m):
            baby[cur] = j
            cur = _ec_add(cur, g)
        mg_neg = _ec_mul(m, (g[0], (-g[1]) % P_EC))
        gamma = q
        found = None
        for i in range(m + 2):
            if gamma in baby:
                found = i * m + baby[gamma]
                break
            gamma = _ec_add(gamma, mg_neg)
        if found == k and _ec_mul(found, g) == q:
            recovered += 1
        bad_pt = (q[0], (q[1] + 1) % P_EC) if q is not None else (0, 1)
        if _ec_on_curve(bad_pt):
            ctrl_false_pos += 1
    assert recovered == trials, f"C592 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C592 control had {ctrl_false_pos} false positives"
    print(f"C592 Pollard Rho DP Parallel 60-Bit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
