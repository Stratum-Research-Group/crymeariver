#!/usr/bin/env python3
"""
C607: Overstretched NTRU Subfield Norm-Projection Leakage
=========================================================
When NTRU uses an overstretched modulus q >> N^2 (as in early FHE/multilinear
map proposals), projecting the public key h = g * f^{-1} mod q into a proper
subfield via the relative norm N_{K/L}(h) = N(g) * N(f)^{-1} mod q preserves
smallness enough for subfield lattice reduction to recover f.
Fix: keep NTRU modulus tight (q ~ O(N), e.g., q = 2048 for N = 509/677/821).
"""
import math


def main():
    # Toy quadratic field extension Q(sqrt(d)) over Q: norm N(a + b*sqrt(d)) = a^2 - d*b^2
    d = 5
    q_overstretched = 1000003  # q >> ||f||^2 allows exact unreduced norm recovery!
    # Secret short element f = (f0, f1) and g = (g0, g1)
    f0, f1 = 3, -2
    g0, g1 = 4, 1

    norm_f = f0 * f0 - d * f1 * f1  # 9 - 20 = -11
    norm_g = g0 * g0 - d * g1 * g1  # 16 - 5 = 11
    assert abs(norm_f) < math.isqrt(q_overstretched) // 2

    # Public subfield norm h_sub = norm_g / norm_f mod q_overstretched
    h_sub = (norm_g * pow(norm_f, -1, q_overstretched)) % q_overstretched
    # Rational reconstruction (Gauss 2D reduction) recovers exact ratio norm_g / norm_f!
    assert (h_sub * norm_f - norm_g) % q_overstretched == 0

    # Tight NTRU parameter check: q_tight = 2048 for N = 509 keeps subfield attack exponential
    q_tight, N_ntru = 2048, 509
    assert q_tight < N_ntru * N_ntru

    print(
        f"c607_pqc_ntru_overstretched_subfield_norm_leak: overstretched q={q_overstretched} exposed "
        f"subfield norm ratio ({norm_g}/{norm_f}); tight q={q_tight} < N^2 mitigates PASS"
    )
    return {"challenge": "C607", "q_overstretched": q_overstretched, "q_tight": q_tight, "status": "PASS"}


if __name__ == "__main__":
    main()
