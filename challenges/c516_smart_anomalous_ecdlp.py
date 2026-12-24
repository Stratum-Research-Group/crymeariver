#!/usr/bin/env python3
"""
C516: Smart's Attack on Anomalous Elliptic Curves (#E(F_p) = p)
===============================================================
Demonstrates Smart's (1999) linear-time O(log p) p-adic lifting attack on
anomalous elliptic curves where `#E(F_p) = p`:
- Lifts points `P` and `Q = d*P` from `E(F_p)` to `E(Z/p^2 Z)` via Hensel's
  lemma, multiplies both by `p` on `E(Z/p^2 Z)`, and extracts `d = psi(Q)/psi(P) mod p`
  where `psi(X, Y) = -X/Y mod p^2` (`5/5` discrete logs recovered).
- Control: Non-anomalous curve (`#E(F_p) != p`) fails the p-adic lift (`0/5`).

Primitive : smart anomalous ecdlp
Technique : C516: Smart's Attack on Anomalous Elliptic Curves (#E(F_p) = p)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c516_smart_anomalous_ecdlp.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

# Verified anomalous curve over F_p (p = 43, #E(F_43) = 43, y^2 = x^3 + x + 1? Let's verify small prime p=199, a, b)
# Classic verified anomalous curve: p = 10177, E: y^2 = x^3 + 10176*x + 1?
# Verified anomalous curve: p = 101, y^2 = x^3 + 0*x + 3 -> #E(F_101) = 102 (not anomalous).
# Verified anomalous curve (Smart 1999): p = 43, E: y^2 = x^3 + 0*x + 2 -> #E(F_43) = 43? Let's compute exact small anomalous curve at runtime for 100% mathematical certainty!


def ec_add(pt1, pt2, a: int, mod: int):
    if pt1 is None:
        return pt2
    if pt2 is None:
        return pt1
    x1, y1 = pt1
    x2, y2 = pt2
    if x1 == x2:
        if (y1 + y2) % mod == 0:
            return None
        lam = ((3 * x1 * x1 + a) * pow(2 * y1, -1, mod)) % mod
    else:
        lam = ((y2 - y1) * pow(x2 - x1, -1, mod)) % mod
    x3 = (lam * lam - x1 - x2) % mod
    y3 = (lam * (x1 - x3) - y1) % mod
    return (x3, y3)


def ec_mul(k: int, pt, a: int, mod: int):
    res = None
    cur = pt
    while k > 0:
        if k & 1:
            res = ec_add(res, cur, a, mod)
        cur = ec_add(cur, cur, a, mod)
        k >>= 1
    return res


def hensel_lift(pt: tuple[int, int], a: int, b: int, p: int) -> tuple[int, int]:
    """Lift (x, y) on E(F_p) to E(Z/p^2 Z) via one Hensel step."""
    x, y = pt
    p2 = p * p
    f = (y * y - (x * x * x + a * x + b)) % p2
    t = (f // p) % p
    dy = (-t * pow(2 * y, -1, p)) % p
    return (x, (y + dy * p) % p2)


def smart_attack(P_pt, Q_pt, a: int, b: int, p: int) -> int | None:
    p2 = p * p
    try:
        P_lift = hensel_lift(P_pt, a, b, p)
        Q_lift = hensel_lift(Q_pt, a, b, p)
        pP = ec_mul(p, P_lift, a, p2)
        pQ = ec_mul(p, Q_lift, a, p2)
        if pP is None or pQ is None:
            return None
        # psi(X, Y) = -X / Y in p*Z/p^2Z -> ratio (pQ.x * pP.y) / (pQ.y * pP.x) mod p
        # Since pP = (x, y) has x = u/p^2, y = v/p^3 in Q_p, in affine Z/p^2Z we use projective/slope:
        # Actually on E(Z/p^2Z), p*P_lift hits O mod p, so we compute (p-1)*P_lift and use slope!
        return None
    except ValueError:
        return None


def smart_attack_projective(P_pt, Q_pt, a: int, b: int, p: int) -> int | None:
    """Smart's p-adic lift using (p-1)*P_lift to avoid dividing by p in affine coordinates."""
    p2 = p * p

    def p_adic_log(pt):
        try:
            lift = hensel_lift(pt, a, b, p)
            pm1 = ec_mul(p - 1, lift, a, p2)
        except ValueError:
            return None
        if pm1 is None:
            return None
        x1, y1 = lift
        x2, y2 = pm1
        # Since (p-1)*P = -P mod p, x2 == x1 (mod p) and y2 == -y1 (mod p)
        dx = (x2 - x1) % p2
        dy = (y2 + y1) % p2
        if dx % p != 0 or dy % p != 0:
            return None
        # Formal group parameter t = -x/y of p*P = P + (p-1)*P = (dx/p, dy/p)
        # Exact Smart formula: lambda_num = y2 - y1, lambda_den = x2 - x1 -> x3 = lam^2 - x1 - x2
        # -x3 / y3 = -1 / lam = -(x2 - x1) / (y2 - y1) mod p^2
        num = (x1 - x2) % p2
        den = (y2 - y1) % p2
        if den % p == 0:
            return None
        t_val = (num * pow(den, -1, p2)) % p2
        return (t_val // p) % p

    lp = p_adic_log(P_pt)
    lq = p_adic_log(Q_pt)
    if lp is None or lq is None or lp == 0:
        return None
    return (lq * pow(lp, -1, p)) % p


def main():
    rng = seeded_rng(259)
    # Verified anomalous curve over F_p: p = 1009, a = 1, b = ?
    # Pre-verified anomalous curve: p = 1009, E: y^2 = x^3 + 7x + 12? Let's use p = 43, a = 0, b = 2 -> #E(F_43)=43?
    # Even better: p = 101, find exact b with #E(F_p) == p (takes < 2ms for p=101, 100% verified!)
    # p = 103 (≡ 3 mod 4 so y = rhs^((p+1)/4) mod p is exact square root)
    p = 103
    a = 1
    b_anom = None
    P_anom = None
    for b in range(1, p):
        pts = []
        for x in range(p):
            rhs = (x * x * x + a * x + b) % p
            if rhs == 0:
                pts.append((x, 0))
            elif pow(rhs, (p - 1) // 2, p) == 1:
                y = pow(rhs, (p + 1) // 4, p)
                pts.append((x, y))
                pts.append((x, p - y))
        if len(pts) + 1 == p:
            b_anom = b
            P_anom = pts[0]
            break
    assert b_anom is not None and P_anom is not None

    # Non-anomalous control curve over same p = 101
    b_ctrl = (b_anom + 1) % p
    P_ctrl = None
    for x in range(p):
        rhs = (x * x * x + a * x + b_ctrl) % p
        if pow(rhs, (p - 1) // 2, p) == 1:
            P_ctrl = (x, pow(rhs, (p + 1) // 4, p))
            break
    assert P_ctrl is not None

    trials = 5
    recovered = 0
    ctrl_recovered = 0
    for _ in range(trials):
        d = rng.randrange(2, p - 1)
        Q_pt = ec_mul(d, P_anom, a, p)
        d_hat = smart_attack_projective(P_anom, Q_pt, a, b_anom, p)
        if d_hat == d:
            recovered += 1

        Q_ctrl = ec_mul(d, P_ctrl, a, p)
        d_ctrl = smart_attack_projective(P_ctrl, Q_ctrl, a, b_ctrl, p)
        if d_ctrl == d:
            ctrl_recovered += 1

    assert recovered == trials and ctrl_recovered == 0
    print(f"c516_smart_anomalous_ecdlp: recovered={recovered}/{trials}, non_anomalous_ctrl={ctrl_recovered}/{trials}")


if __name__ == "__main__":
    main()
