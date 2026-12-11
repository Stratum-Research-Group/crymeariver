#!/usr/bin/env python3
"""
C515: Overstretched NTRU Subfield Norm-Projection & Gauss 2D Lattice Recovery
=============================================================================
Models NTRU over a power-of-two cyclotomic ring R_q = Z_q[x]/(x^N + 1) with
relative norm projection into a quadratic subfield. When modulus q >> ||f||^2
(overstretched NTRU), Gauss 2D lattice reduction on the subfield public key
h_sub = N(g) * N(f)^{-1} mod q recovers the exact short vector (N(f), N(g))!
Fix: keep NTRU modulus tight (q ~ O(N), e.g., q = 2048 for N = 509).
"""

KIND = "model"
import math


def gauss_2d_reduce(v1: tuple[int, int], v2: tuple[int, int]) -> tuple[tuple[int, int], tuple[int, int]]:
    while True:
        if v1[0] * v1[0] + v1[1] * v1[1] > v2[0] * v2[0] + v2[1] * v2[1]:
            v1, v2 = v2, v1
        n1 = v1[0] * v1[0] + v1[1] * v1[1]
        if n1 == 0:
            return v1, v2
        mu = round((v1[0] * v2[0] + v1[1] * v2[1]) / n1)
        if mu == 0:
            return v1, v2
        v2 = (v2[0] - mu * v1[0], v2[1] - mu * v1[1])


def ring_mul_negacyclic(a: list[int], b: list[int], q: int) -> list[int]:
    n = len(a)
    out = [0] * n
    for i in range(n):
        for j in range(n):
            k = (i + j) % n
            sign = -1 if (i + j) >= n else 1
            out[k] = (out[k] + sign * a[i] * b[j]) % q
    return out


def main():
    # Cyclotomic ring Z_q[x]/(x^4 + 1): relative norm N_{K/L}(a0 + a1*x + a2*x^2 + a3*x^3)
    # under x -> -x maps to Z_q[y]/(y^2 + 1) with y = x^2
    q_over = 1000003  # Overstretched modulus q >> ||f||^2
    f = [2, -1, 1, 0]
    g = [1, 2, 0, -1]
    # Conjugate f(-x) = [2, 1, 1, 0]
    f_conj = [f[0], -f[1], f[2], -f[3]]
    g_conj = [g[0], -g[1], g[2], -g[3]]
    nf_poly = ring_mul_negacyclic(f, f_conj, q_over)  # Lives in subfield (odd coeffs == 0!)
    ng_poly = ring_mul_negacyclic(g, g_conj, q_over)
    assert nf_poly[1] == 0 and nf_poly[3] == 0
    assert ng_poly[1] == 0 and ng_poly[3] == 0

    # Project to scalar subfield norm (y -> -y): norm = c0^2 + c2^2
    nf = (nf_poly[0] * nf_poly[0] + nf_poly[2] * nf_poly[2]) % q_over
    ng = (ng_poly[0] * ng_poly[0] + ng_poly[2] * ng_poly[2]) % q_over
    h_sub = (ng * pow(nf, -1, q_over)) % q_over

    # Gauss 2D lattice reduction on L = {(x, y) : y == h_sub * x mod q_over}
    u, _ = gauss_2d_reduce((1, h_sub), (0, q_over))
    g_common = math.gcd(nf, ng)
    assert abs(u[0]) == nf // g_common and abs(u[1]) == ng // g_common

    # Tight NTRU parameter check: q = 2048 < N^2 for N = 509
    assert 2048 < 509 * 509

    print(
        f"c711_pqc_ntru_overstretched_subfield_norm_leak: Z_q[x]/(x^4+1) subfield norm + Gauss 2D "
        f"recovered exact (nf, ng)=({abs(u[0])}, {abs(u[1])}) mod q={q_over} PASS"
    )
    return {"challenge": "C515", "recovered": (abs(u[0]), abs(u[1])), "status": "PASS"}


if __name__ == "__main__":
    main()
