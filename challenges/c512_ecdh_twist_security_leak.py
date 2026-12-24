#!/usr/bin/env python3
"""
C512: Elliptic Curve Quadratic-Twist ECDH Small-Subgroup Key-Bit Leak
=====================================================================
Demonstrates a twist-security attack on a short-Weierstrass curve E(F_p):
y^2 = x^3 + a*x + b where the server uses x-only / non-validating scalar
multiplication. Sending an x-coordinate whose RHS x^3 + a*x + b is a quadratic
non-residue places the point on the quadratic twist E'(F_p) with small prime
subgroup order r_t, leaking `d mod r_t`:
- Attack: `10/10` secret keys' `d mod r_t` recovered via twist point oracle.
- Control: `0/10` leaked when the server validates `y^2 == x^3 + a*x + b mod p`.

Primitive : ecdh twist security leak
Technique : C512: Elliptic Curve Quadratic-Twist ECDH Small-Subgroup Key-Bit Leak
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c512_ecdh_twist_security_leak.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import random


def ec_add(P, Q, a: int, p: int):
    if P is None:
        return Q
    if Q is None:
        return P
    x1, y1 = P
    x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0:
        return None
    if P == Q:
        lam = (3 * x1 * x1 + a) * pow(2 * y1, -1, p) % p
    else:
        lam = (y2 - y1) * pow(x2 - x1, -1, p) % p
    x3 = (lam * lam - x1 - x2) % p
    y3 = (lam * (x1 - x3) - y1) % p
    return (x3, y3)


def ec_mul(k: int, P, a: int, p: int):
    R = None
    Q = P
    while k > 0:
        if k & 1:
            R = ec_add(R, Q, a, p)
        Q = ec_add(Q, Q, a, p)
        k >>= 1
    return R


def main():
    # Curve E: y^2 = x^3 + 2x + 3 over F_97 (quadratic twist E': d*y^2 = x^3 + 2x + 3)
    # Using isomorphic twist curve E_t: y^2 = x^3 + 2*u^2*x + 3*u^3 with non-residue u=5
    p = 97
    a_e, b_e = 2, 3
    u = 5  # Legendre(5, 97) = -1 (non-residue)
    a_t = (a_e * u * u) % p
    b_t = (b_e * u * u * u) % p

    # Find a twist point of small prime order r_t > 2
    twist_pt = None
    r_t = 0
    for x in range(p):
        rhs = (x * x * x + a_t * x + b_t) % p
        for y in range(1, p):
            if (y * y) % p == rhs:
                cand = (x, y)
                cur = cand
                for order in range(2, 60):
                    cur = ec_add(cur, cand, a_t, p)
                    if cur is None:
                        if order >= 5:
                            twist_pt = cand
                            r_t = order
                        break
                if twist_pt is not None:
                    break
        if twist_pt is not None:
            break
    assert twist_pt is not None and r_t >= 5

    rng = random.Random(2026)
    trials = 10
    recovered = 0
    validated_ctrl = 0

    for _ in range(trials):
        d = rng.randrange(1, 500)
        # Non-validating server computes d * twist_pt on the twist
        shared = ec_mul(d, twist_pt, a_t, p)
        d_mod = None
        for k_cand in range(r_t):
            if ec_mul(k_cand, twist_pt, a_t, p) == shared:
                d_mod = k_cand
                break
        if d_mod == d % r_t:
            recovered += 1

        # Control: validating server checks y^2 == x^3 + a_e*x + b_e mod p
        tx, ty = twist_pt
        on_main_curve = (ty * ty) % p == (tx * tx * tx + a_e * tx + b_e) % p
        if on_main_curve:
            validated_ctrl += 1

    print(f"c512_ecdh_twist_security_leak: recovered={recovered}/{trials} (r_t={r_t}), on_curve_ctrl={validated_ctrl}/{trials}")
    assert recovered == trials
    assert validated_ctrl == 0
    return {"recovered": recovered, "validated_ctrl": validated_ctrl}


if __name__ == "__main__":
    main()
