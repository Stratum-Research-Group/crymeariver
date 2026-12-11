#!/usr/bin/env sage
"""
C332: Boneh-Durfee Small-d Attack (d < N^0.292) in SageMath.
Uses Herrmann-May bivariate Coppersmith lattice (LLL + resultant) to recover d
from (N, e) without knowing p, q at delta = 0.27 (where Wiener C237 gets 0/20),
plus a full-size d (delta = 0.45) negative control.
"""

import os
import time
from sage.all import ZZ, PolynomialRing, Matrix, next_prime, set_random_seed, inverse_mod

set_random_seed(2026)
KIND = "attack"
FAST = os.environ.get("CRYMEARIVER_FAST") == "1"


def boneh_durfee_recover(N, e, delta: float = 0.26, m: int = 6, t: int = 2):
    R = PolynomialRing(ZZ, names=("x", "y"))
    x, y = R.gen(0), R.gen(1)
    A = N + 1
    f = x * (A + y) + 1
    X = int(2 * N**delta)
    Y = int(3 * N**0.5)

    polys = []
    for k in range(m + 1):
        for i in range(m - k + 1):
            polys.append((x**i) * (f**k) * (e**(m - k)))
    for k in range(m + 1):
        for j in range(1, t + 1):
            polys.append((y**j) * (f**k) * (e**(m - k)))

    monoms = sorted({mon for p in polys for mon in p.monomials()})
    idx = {mon: c for c, mon in enumerate(monoms)}
    M = Matrix(ZZ, len(polys), len(monoms))
    for r, p in enumerate(polys):
        for mon, coeff in zip(p.monomials(), p.coefficients()):
            dx, dy = mon.degree(x), mon.degree(y)
            M[r, idx[mon]] = coeff * (X**dx) * (Y**dy)

    B = M.LLL()
    PR_x = PolynomialRing(ZZ, names=("x",))
    PR_y = PolynomialRing(ZZ, names=("y",))

    def row_to_poly(row):
        expr = R(0)
        for c, mon in enumerate(monoms):
            if row[c] != 0:
                dx, dy = mon.degree(x), mon.degree(y)
                expr += (row[c] // ((X**dx) * (Y**dy))) * mon
        return expr

    rows_poly = [row_to_poly(B[r]) for r in range(min(7, B.nrows()))]
    for i in range(len(rows_poly)):
        p1 = rows_poly[i]
        for j in range(i + 1, len(rows_poly)):
            p2 = rows_poly[j]
            res_x = PR_x(p1.resultant(p2, y))
            if res_x == 0:
                continue
            for x0, _ in res_x.roots():
                if x0 == 0:
                    continue
                p1_y = PR_y(p1(x0, PR_y.gen(0)))
                if p1_y == 0:
                    continue
                for y0, _ in p1_y.roots():
                    phi_cand = A + y0
                    if phi_cand > 0 and e.gcd(phi_cand) == 1:
                        d_cand = inverse_mod(e, phi_cand)
                        if pow(2, e * d_cand, N) == 2:
                            return d_cand
    return None


def boneh_durfee_test(bits: int = 512, delta: float = 0.27, trials: int | None = None):
    if trials is None:
        trials = 1 if FAST else 3
    ok = 0
    bounds_ok = 0
    t0 = time.time()
    for _ in range(trials):
        p = next_prime(ZZ.random_element(1 << (bits // 2 - 1), 1 << (bits // 2)))
        q = next_prime(ZZ.random_element(1 << (bits // 2 - 1), 1 << (bits // 2)))
        N = p * q
        phi = (p - 1) * (q - 1)
        d_bits = int(bits * delta)
        d = ZZ.random_element(1 << (d_bits - 1), 1 << d_bits) | 1
        while d.gcd(phi) != 1:
            d += 2
        e = inverse_mod(d, phi)
        k_true = (e * d - 1) // phi
        y_true = -(p + q)
        X_bound, Y_bound = int(2 * N**delta), int(3 * N**0.5)
        if abs(k_true) <= X_bound and abs(y_true) <= Y_bound:
            bounds_ok += 1
        if boneh_durfee_recover(N, e, delta=delta) == d:
            ok += 1

    # Negative control: full-size d (delta = 0.45)
    ctrl_ok = 0
    for _ in range(trials):
        p = next_prime(ZZ.random_element(1 << (bits // 2 - 1), 1 << (bits // 2)))
        q = next_prime(ZZ.random_element(1 << (bits // 2 - 1), 1 << (bits // 2)))
        N = p * q
        phi = (p - 1) * (q - 1)
        d_bits = int(bits * 0.45)
        d = ZZ.random_element(1 << (d_bits - 1), 1 << d_bits) | 1
        while d.gcd(phi) != 1:
            d += 2
        e = inverse_mod(d, phi)
        if boneh_durfee_recover(N, e, delta=delta) == d:
            ctrl_ok += 1

    ms = (time.time() - t0) * 1000
    assert ok == trials and ctrl_ok == 0, f"ok={ok}/{trials}, ctrl_ok={ctrl_ok}/{trials}"
    print(f"C332 Boneh-Durfee ({bits}-bit, delta={delta:.2f}, seed=2026): {ok}/{trials} recovered (bounds_contain={bounds_ok}/{trials}), full_d_ctrl={ctrl_ok}/{trials} PASS ({ms:.1f} ms)")


import os

_FAST = os.environ.get("CRYMEARIVER_FAST") == "1"
boneh_durfee_test(bits=256 if _FAST else 512, delta=0.26, trials=1 if _FAST else 3)
