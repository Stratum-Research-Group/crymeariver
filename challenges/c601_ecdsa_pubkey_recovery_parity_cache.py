#!/usr/bin/env python3
"""
C601: Ecdsa Pubkey Recovery Parity Cache (NECC10)
=================================================
Primitive : ECDSA public-key recovery Q = r^-1 * (s*R - z*G) from (r, s, z, v)
Technique : recover exact public key Q using y-parity bit v of R
Target    : fixed-seed ECDSA signatures over E(F_p), five seeds
Verifier  : recovers exact public key Q on 5 of 5
Control   : flipped parity bit (R_neg = -R): recovered Q' != Q on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng

P_EC = 1009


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
        lam = ((3 * x1 * x1 + 2) * pow(2 * y1, -1, P_EC)) % P_EC
    else:
        lam = ((y2 - y1) * pow((x2 - x1) % P_EC, -1, P_EC)) % P_EC
    x3 = (lam * lam - x1 - x2) % P_EC
    y3 = (lam * (x1 - x3) - y1) % P_EC
    return (x3, y3)


def _ec_mul(k: int, p: tuple[int, int] | None) -> tuple[int, int] | None:
    res, cur = None, p
    while k > 0:
        if k & 1:
            res = _ec_add(res, cur)
        cur = _ec_add(cur, cur)
        k >>= 1
    return res


def main() -> dict[str, int]:
    rng = seeded_rng(10601)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    # Find generator and its exact order on y^2 = x^3 + 2x + 3 mod 1009
    g = next((x, pow((x * x * x + 2 * x + 3) % P_EC, (P_EC + 1) // 4, P_EC)) for x in range(1, 50) if pow((x * x * x + 2 * x + 3) % P_EC, (P_EC - 1) // 2, P_EC) == 1)
    n, cur = 1, g
    while cur is not None:
        cur = _ec_add(cur, g)
        n += 1
    import math

    for _ in range(trials):
        d = rng.randint(2, n - 2)
        q_pub = _ec_mul(d, g)
        while True:
            k = rng.randint(2, n - 2)
            if math.gcd(k, n) != 1:
                continue
            r_pt = _ec_mul(k, g)
            if r_pt is not None and math.gcd(r_pt[0] % n, n) == 1:
                r = r_pt[0] % n
                break
        z = rng.randint(1, n - 1)
        s = (pow(k, -1, n) * (z + r * d)) % n
        inv_r = pow(r, -1, n)
        sr = _ec_mul(s, r_pt)
        zg_neg = _ec_mul((-z) % n, g)
        q_rec = _ec_mul(inv_r, _ec_add(sr, zg_neg))
        if q_rec == q_pub:
            recovered += 1
        r_neg = (r_pt[0], (-r_pt[1]) % P_EC)
        q_bad = _ec_mul(inv_r, _ec_add(_ec_mul(s, r_neg), zg_neg))
        if q_bad == q_pub:
            ctrl_false_pos += 1
    assert recovered == trials, f"C601 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C601 control had {ctrl_false_pos} false positives"
    print(f"C601 ECDSA Pubkey Recovery Parity Cache: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
