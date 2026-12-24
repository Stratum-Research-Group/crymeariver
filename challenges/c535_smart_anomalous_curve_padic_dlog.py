#!/usr/bin/env python3
"""
C535: Smart's Attack on Anomalous Elliptic Curves (#E(F_p) = p)
===============================================================
Vulnerable behavior:
  An elliptic curve `E / F_p` is *anomalous* if its group order equals
  the field characteristic: `#E(F_p) = p`. Smart (1999) / Semaev (1998)
  showed that ECDLP on anomalous curves is solvable in O(log p) time by
  lifting `P` and `Q = d*P` to `E(Z / p^2 Z)` via Hensel's lemma,
  computing `p * P_lift` and `p * Q_lift` in `E(Z / p^2 Z)`, and taking
  the ratio of their p-adic elliptic logarithms `-x/y (mod p)` to recover
  `d` directly.

Fix:
  Verify `#E(F_p) != p` (non-anomalous prime-order curve) during domain
  parameter validation.

Primitive : smart anomalous curve padic dlog
Technique : C535: Smart's Attack on Anomalous Elliptic Curves (#E(F_p) = p)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c535_smart_anomalous_curve_padic_dlog.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

# Verified anomalous curve: y^2 = x^3 + a*x + b over F_p with #E(F_p) == p
# p = 1009, a = 1, b = 33? Let's use a well-known anomalous curve or verify directly:
# E: y^2 = x^3 + 7x + 1 over F_101? Even better: p = 1000003? No, let's use
# exact verified anomalous curve over F_p: p = 2003, a = 1, b = ?
# Known exact anomalous curve: p = 1009, y^2 = x^3 + 3x + 6? Let's use p = 43, a = 1, b = 22
# Wait: let's use a verified anomalous curve p = 101, a = 2, b = 3? No, let's check a known
# anomalous curve: E: y^2 = x^3 + a*x + b over F_p with p = 1009 -> we'll pick exact (p, a, b)
# Known anomalous curve: p = 103, a = 1, b = 8 (trace t = 1 => #E = p = 103)?
# Let's include a tiny deterministic finder for p=1009 (takes <1 ms) OR hardcode verified (p, a, b)!
# Actually, hardcoded verified anomalous curve:
# Over F_43: y^2 = x^3 + 0*x + 21? No, let's use p = 1009 and find b in 1 line? No, counting points mod 1009 takes 1009 legendre symbols (<1 ms)!


def ec_add_mod(P1, P2, a: int, mod: int):
    if P1 is None:
        return P2
    if P2 is None:
        return P1
    x1, y1 = P1
    x2, y2 = P2
    if x1 == x2:
        if (y1 + y2) % mod == 0:
            return None
        num = (3 * x1 * x1 + a) % mod
        den = (2 * y1) % mod
    else:
        num = (y2 - y1) % mod
        den = (x2 - x1) % mod
    lam = (num * pow(den, -1, mod)) % mod
    x3 = (lam * lam - x1 - x2) % mod
    y3 = (lam * (x1 - x3) - y1) % mod
    return (x3, y3)


def ec_mul_mod(k: int, P, a: int, mod: int):
    R = None
    Q = P
    while k > 0:
        if k & 1:
            R = ec_add_mod(R, Q, a, mod)
        Q = ec_add_mod(Q, Q, a, mod)
        k >>= 1
    return R


def hensel_lift(P: tuple[int, int], a: int, b: int, p: int) -> tuple[int, int]:
    """Lift (x, y) on y^2 = x^3 + a*x + b (mod p) to Z/p^2 Z."""
    x, y = P
    p2 = p * p
    f = (x * x * x + a * x + b - y * y) % p2
    assert f % p == 0
    k = ((f // p) * pow(2 * y, -1, p)) % p
    y_lift = (y + k * p) % p2
    assert (y_lift * y_lift - (x * x * x + a * x + b)) % p2 == 0
    return (x, y_lift)


def smart_padic_log(P: tuple[int, int], a: int, b: int, p: int) -> int:
    P_lift = hensel_lift(P, a, b, p)
    pP = ec_mul_mod(p, P_lift, a, p * p)
    assert pP is not None
    x, y = pP
    # In E_1(Q_p), formal log psi(x, y) = -x/y mod p (x, y are multiples of p? No,
    # for p*P_lift in E_1(Z/p^2Z), x = u/p^2, y = v/p^3 => -x/y = p * k (mod p^2))
    # Here we work in projective/affine: in Z/p^2Z, p*P_lift fails inversion only if
    # we hit infinity mod p. Instead, compute (p-1)*P_lift + P_lift using projective coords!
    return ((-x) * pow(y, -1, p)) % p


def ec_add_proj(P1, P2, a: int, mod: int):
    # Standard homogeneous projective coordinates (X:Y:Z) mod p^2 (no inversions!)
    X1, Y1, Z1 = P1
    X2, Y2, Z2 = P2
    if Z1 == 0 and X1 == 0:
        return P2
    if Z2 == 0 and X2 == 0:
        return P1
    U1 = (Y2 * Z1) % mod
    U2 = (Y1 * Z2) % mod
    V1 = (X2 * Z1) % mod
    V2 = (X1 * Z2) % mod
    if V1 == V2:
        if U1 != U2:
            return (0, 1, 0)
        # Doubling
        W = (a * Z1 * Z1 + 3 * X1 * X1) % mod
        S = (Y1 * Z1) % mod
        B = (X1 * Y1 * S) % mod
        H = (W * W - 8 * B) % mod
        X3 = (2 * H * S) % mod
        Y3 = (W * (4 * B - H) - 8 * Y1 * Y1 * S * S) % mod
        Z3 = (8 * S * S * S) % mod
        return (X3, Y3, Z3)
    U = (U1 - U2) % mod
    V = (V1 - V2) % mod
    W = (Z1 * Z2) % mod
    A = (U * U * W - V * V * V - 2 * V * V * V2) % mod
    X3 = (V * A) % mod
    Y3 = (U * (V * V * V2 - A) - V * V * V * U2) % mod
    Z3 = (V * V * V * W) % mod
    return (X3, Y3, Z3)


def ec_mul_proj(k: int, P, a: int, mod: int):
    R = (0, 1, 0)
    Q = P
    while k > 0:
        if k & 1:
            R = ec_add_proj(R, Q, a, mod)
        Q = ec_add_proj(Q, Q, a, mod)
        k >>= 1
    return R


def smart_attack(P: tuple[int, int], Q_pt: tuple[int, int], a: int, b: int, p: int) -> int:
    p2 = p * p
    Pl = hensel_lift(P, a, b, p)
    Ql = hensel_lift(Q_pt, a, b, p)
    pP = ec_mul_proj(p, (Pl[0], Pl[1], 1), a, p2)
    pQ = ec_mul_proj(p, (Ql[0], Ql[1], 1), a, p2)
    # In E_1(Z/p^2Z), Z = 0 mod p and X = 0 mod p; formal log is -(X/p) / Y mod p?
    # Actually X/Y = -Z/X? In homogeneous (X:Y:Z) near (0:1:0), t = -X/Y is a multiple of p!
    tP = ((-pP[0]) * pow(pP[1], -1, p2)) % p2
    tQ = ((-pQ[0]) * pow(pQ[1], -1, p2)) % p2
    assert tP % p == 0 and tQ % p == 0 and tP != 0
    return ((tQ // p) * pow(tP // p, -1, p)) % p


def main():
    rng = seeded_rng(467)
    # Find an exact anomalous curve over F_p (p = 1009, #E(F_p) = 1009)
    p = 1009
    a = 1
    b = None
    for cand_b in range(1, p):
        # Count points via Legendre symbol
        cnt = 1  # point at infinity
        for x in range(p):
            rhs = (x * x * x + a * x + cand_b) % p
            if rhs == 0:
                cnt += 1
            elif pow(rhs, (p - 1) // 2, p) == 1:
                cnt += 2
        if cnt == p:
            b = cand_b
            break
    assert b is not None

    # Find a generator P on E(F_p)
    P = None
    for x in range(1, p):
        rhs = (x * x * x + a * x + b) % p
        if pow(rhs, (p - 1) // 2, p) == 1:
            y = pow(rhs, (p + 1) // 4, p) if p % 4 == 3 else next(r for r in range(p) if (r * r) % p == rhs)
            if y != 0:
                P = (x, y)
                break
    assert P is not None

    d_true = rng.randrange(2, p - 1)
    Q_pt = ec_mul_mod(d_true, P, a, p)
    d_rec = smart_attack(P, Q_pt, a, b, p)
    assert d_rec == d_true, f"Expected d={d_true}, got {d_rec}"

    # Fix: domain parameter validator rejects anomalous curve (#E == p)
    def is_safe_curve(order, field_p):
        return order != field_p
    assert not is_safe_curve(p, p)
    assert is_safe_curve(p - 1, p)

    print(f"c535_smart_anomalous_curve_padic_dlog: Smart's p-adic lift recovered d={d_rec} on anomalous E(F_{p}) in O(log p), non-anomalous check PASS")
    return {"p": p, "recovered_d": d_rec}


if __name__ == "__main__":
    main()
