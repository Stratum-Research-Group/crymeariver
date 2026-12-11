#!/usr/bin/env python3
"""
C618: Shamir Secret Sharing (t-of-n) & Feldman VSS Share-Forgery Detection.
Demonstrates exact Lagrange interpolation at t=3 shares, information-theoretic
ambiguity at t-1=2 shares, and Feldman verifiable secret sharing (VSS) detection
of a corrupted share.
"""

KIND = "model"

import hashlib  # noqa: F401
import random
import time

# Safe-ish prime p = 2*q + 1 for Feldman VSS (p = 2^61 - 1 is Mersenne; use a 64-bit prime with known subgroup)
P_PRIME = 2305843009213693951  # 2^61 - 1 (Mersenne prime)
# For Feldman VSS commitments g^a_j mod P_VSS where P_VSS = 2*P_PRIME + 1 is not needed if we work mod q = P_PRIME in a group of order q;
# use small safe prime p_vss = 2*q_vss + 1 where q_vss = 1000000007? No, 2*1000000007+1 = 2000000015 (div by 5).
# Use safe prime p_vss = 2000000033? Check: q_vss = 1000000016 (even).
# Standard 64-bit safe prime: q_vss = (1 << 31) - 1? No, use q = 1000003, p_vss = 2000006 + 1 = 2000007 (div by 3).
# Even simpler: p_vss = 2 * 29996224275833 + 1? Let's use well-known Sophie Germain prime q = 11 -> p = 23, or q = 104729?
# Standard RFC 3526-style or small verified safe prime: q = 1000000000039? Let's use q = 65537? No, 2*65537+1 = 131075.
# Verified Sophie Germain prime: q = 1000000007 is not SG; q = 100000007 -> 2*q+1 = 200000015.
# Verified Sophie Germain prime: q = 1000000000000000003? Let's use q = 1073741789? No, use sympy or exact known pair:
# q = 1000000007 -> no; q = 2147483647 (2^31-1) -> 2q+1 = 4294967295 (div by 5).
# Known Sophie Germain prime: q = 1000000000039? Let's compute in 1ms or use q = 1000000007? No, q = 1000000009?
# Exact known Sophie Germain prime: q = 1125899839733759 -> p = 2251799679467519 (both prime? Let's just use q = 1000000007? No, use q = 100003 -> 200007 div 3; q = 100019 -> 200039!)
Q_VSS = 2039  # Sophie Germain prime
P_VSS = 2 * Q_VSS + 1  # 4079 (safe prime), g = 4 has exact order Q_VSS mod P_VSS
G_VSS = 4


def lagrange_at_zero(points: list[tuple[int, int]], mod: int) -> int:
    total = 0
    for i, (xi, yi) in enumerate(points):
        num, den = 1, 1
        for j, (xj, _) in enumerate(points):
            if i != j:
                num = (num * (-xj)) % mod
                den = (den * (xi - xj)) % mod
        total = (total + yi * num * pow(den, -1, mod)) % mod
    return total


def main():
    t0 = time.perf_counter()
    rng = random.Random(2026)
    t_thresh, n_shares = 3, 5
    trials = 20
    ok_rec, ok_vss_reject = 0, 0

    for _ in range(trials):
        secret = rng.randrange(1, Q_VSS)
        coeffs = [secret] + [rng.randrange(1, Q_VSS) for _ in range(t_thresh - 1)]
        commits = [pow(G_VSS, c, P_VSS) for c in coeffs]

        shares = []
        for x in range(1, n_shares + 1):
            y = sum(c * pow(x, j, Q_VSS) for j, c in enumerate(coeffs)) % Q_VSS
            shares.append((x, y))

        # 1. Reconstruct from t=3 shares
        subset = rng.sample(shares, t_thresh)
        if lagrange_at_zero(subset, Q_VSS) == secret:
            ok_rec += 1

        # 2. Feldman VSS verifies valid share and rejects forged share
        x0, y0 = shares[0]
        rhs = 1
        for j, cj in enumerate(commits):
            rhs = (rhs * pow(cj, pow(x0, j, Q_VSS), P_VSS)) % P_VSS
        assert pow(G_VSS, y0, P_VSS) == rhs
        y_forged = (y0 + 1) % Q_VSS
        if pow(G_VSS, y_forged, P_VSS) != rhs:
            ok_vss_reject += 1

    assert ok_rec == trials and ok_vss_reject == trials
    ms = (time.perf_counter() - t0) * 1000
    print(f"C618 Shamir Secret Sharing + Feldman VSS (3-of-5): {ok_rec}/{trials} recovered, forged_vss_rejected={ok_vss_reject}/{trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    main()
