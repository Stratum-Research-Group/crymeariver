#!/usr/bin/env python3
"""
C610: FRI Low-Degree Test Soundness Violation via Predictable Folding Challenge
===============================================================================
In FRI, a prover commits to evaluations of f(X) = f_even(X^2) + X * f_odd(X^2)
and folds with verifier challenge alpha: f'(Y) = f_even(Y) + alpha * f_odd(Y).
If alpha is fixed/predictable before commitment, a cheating prover can craft a
high-degree polynomial where f_even(Y) + alpha * f_odd(Y) cancels high-degree
terms and passes the low-degree check. Fix: derive alpha via Fiat-Shamir over
the Merkle root of the committed evaluations.
"""

KIND = "attack"
import hashlib


def poly_eval(coeffs: list[int], x: int, p: int) -> int:
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % p
    return acc


def fri_fold(coeffs: list[int], alpha: int, p: int) -> list[int]:
    even = coeffs[0::2]
    odd = coeffs[1::2]
    m = max(len(even), len(odd))
    out = []
    for i in range(m):
        e = even[i] if i < len(even) else 0
        o = odd[i] if i < len(odd) else 0
        out.append((e + alpha * o) % p)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_degree(coeffs: list[int]) -> int:
    d = len(coeffs) - 1
    while d > 0 and coeffs[d] == 0:
        d -= 1
    return d


def main():
    p = 10007
    max_folded_deg = 1
    predictable_alpha = 42

    # Attacker crafts degree-5 polynomial whose high-degree even+alpha*odd terms cancel!
    # c2 + alpha*c3 = 0 and c4 + alpha*c5 = 0 mod p
    c3, c5 = 7, 13
    c2 = (-predictable_alpha * c3) % p
    c4 = (-predictable_alpha * c5) % p
    malicious_poly = [5, 11, c2, c3, c4, c5]
    assert poly_degree(malicious_poly) == 5

    folded_vuln = fri_fold(malicious_poly, predictable_alpha, p)
    assert poly_degree(folded_vuln) <= max_folded_deg  # Cheater passes low-degree check!

    # Fix: Fiat-Shamir alpha derived from commitment to evaluations
    evals = [poly_eval(malicious_poly, x, p) for x in range(16)]
    commit = hashlib.sha256(",".join(map(str, evals)).encode()).digest()
    fs_alpha = int.from_bytes(commit[:4], "big") % p
    folded_fixed = fri_fold(malicious_poly, fs_alpha, p)
    fixed_ctrl_forged = poly_degree(folded_fixed) <= max_folded_deg
    assert not fixed_ctrl_forged

    print(
        f"c610_zk_fri_low_degree_proximity_gap_forgery: deg-5 poly folded to deg-{poly_degree(folded_vuln)} "
        f"under fixed alpha={predictable_alpha}; Fiat-Shamir alpha={fs_alpha} exposes deg-{poly_degree(folded_fixed)} PASS"
    )
    return {"challenge": "C610", "vuln_deg": poly_degree(folded_vuln), "fixed_deg": poly_degree(folded_fixed), "status": "PASS"}


if __name__ == "__main__":
    main()
