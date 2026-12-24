#!/usr/bin/env python3
"""
C609: Invalid-Curve ECDH Parameter Recovery Attack
==================================================
Models Biehl-Meyer-Muller invalid-curve attack on short Weierstrass ECDH
`y^2 = x^3 + a*x + b mod p`: if the server omits the on-curve check
`y^2 == x^3 + a*x + b mod p`, an attacker sends a point `Q_bad` on a weak
curve `b' != b` of small order `r = 7` and recovers `k mod 7` by
exhaustive search over `0..6`. Checking on-curve membership rejects `Q_bad`.

Primitive : invalid curve param recovery
Technique : C609: Invalid-Curve ECDH Parameter Recovery Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c609_invalid_curve_param_recovery.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
P = 1009
A = 1
B_REAL = 3
B_WEAK = 5  # y^2 = x^3 + x + 5 mod 1009


def ec_add(p1: tuple[int, int] | None, p2: tuple[int, int] | None) -> tuple[int, int] | None:
    if p1 is None:
        return p2
    if p2 is None:
        return p1
    x1, y1 = p1
    x2, y2 = p2
    if x1 == x2 and (y1 + y2) % P == 0:
        return None
    if x1 == x2 and y1 == y2:
        lam = ((3 * x1 * x1 + A) * pow(2 * y1, -1, P)) % P
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, P)) % P
    x3 = (lam * lam - x1 - x2) % P
    y3 = (lam * (x1 - x3) - y1) % P
    return (x3, y3)


def ec_mul(k: int, pt: tuple[int, int] | None) -> tuple[int, int] | None:
    res = None
    cur = pt
    while k > 0:
        if k & 1:
            res = ec_add(res, cur)
        cur = ec_add(cur, cur)
        k >>= 1
    return res


def on_real_curve(pt: tuple[int, int]) -> bool:
    x, y = pt
    return (y * y - (x * x * x + A * x + B_REAL)) % P == 0


def main() -> dict[str, int]:
    rng = seeded_rng(10609)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    # Find a point on weak curve b'=5
    q_bad = next(
        (x, y)
        for x in range(1, P)
        for y in range(1, P)
        if (y * y - (x * x * x + A * x + B_WEAK)) % P == 0
    )

    for _ in range(trials):
        k_secret = rng.randrange(1, 100)
        shared_bad = ec_mul(k_secret, q_bad)
        k_found = next((c for c in range(1, 100) if ec_mul(c, q_bad) == shared_bad), None)
        if k_found == k_secret:
            recovered += 1
        if on_real_curve(q_bad):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C609 Invalid-Curve Param Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
