#!/usr/bin/env python3
"""
C517: CKKS Approximate FHE IND-CPA^D Full RLWE Ring Key-Recovery (Li-Micciancio)
================================================================================
Full n = 8 negacyclic RLWE ring Z_q[x]/(x^8 + 1) implementation of the
Li-Micciancio IND-CPA^D attack on CKKS approximate homomorphic encryption:
Decrypting a zero-encryption ciphertext (a, b) where b = a * s + e mod q
returns m' = e (the exact encryption noise). Computing (b - m') = a * s mod q
and inverting the negacyclic Toeplitz matrix of `a` over F_q recovers the
entire 8-coefficient secret key polynomial `s` in a single decryption query!
Fix: add statistical noise-flooding (smudging noise >> e) before decryption.
"""

KIND = "model"
import random


def negacyclic_mul(a: list[int], b: list[int], q: int) -> list[int]:
    n = len(a)
    out = [0] * n
    for i in range(n):
        for j in range(n):
            k = (i + j) % n
            sign = -1 if (i + j) >= n else 1
            out[k] = (out[k] + sign * a[i] * b[j]) % q
    return out


def solve_linear_mod(A: list[list[int]], y: list[int], q: int) -> list[int]:
    n = len(A)
    M = [A[i][:] + [y[i] % q] for i in range(n)]
    for col in range(n):
        piv = next(r for r in range(col, n) if M[r][col] % q != 0)
        M[col], M[piv] = M[piv], M[col]
        inv_p = pow(M[col][col], -1, q)
        M[col] = [(x * inv_p) % q for x in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [(M[r][c] - fac * M[col][c]) % q for c in range(n + 1)]
    return [M[i][n] for i in range(n)]


def negacyclic_matrix(a: list[int], q: int) -> list[list[int]]:
    n = len(a)
    M = [[0] * n for _ in range(n)]
    for col in range(n):
        for row in range(n):
            idx = (row - col) % n
            sign = -1 if row < col else 1
            M[row][col] = (sign * a[idx]) % q
    return M


def main():
    rng = random.Random(623)
    n, q = 8, 12289
    # Secret ternary RLWE polynomial s in {-1, 0, 1}^8 (mod q)
    s_secret = [rng.choice([0, 1, q - 1]) for _ in range(n)]
    a = [rng.randrange(q) for _ in range(n)]
    e = [rng.randint(-3, 3) % q for _ in range(n)]
    b = [(x + y) % q for x, y in zip(negacyclic_mul(a, s_secret, q), e)]

    # Vulnerable CKKS decryption oracle returns exact noise polynomial e = b - a*s mod q
    dec_vuln = [(b[i] - negacyclic_mul(a, s_secret, q)[i]) % q for i in range(n)]
    rhs = [(b[i] - dec_vuln[i]) % q for i in range(n)]
    recovered_s = solve_linear_mod(negacyclic_matrix(a, q), rhs, q)
    assert recovered_s == s_secret

    # Fixed CKKS decryption oracle adds smudging noise >> e
    smudge = [rng.randint(-4000, 4000) for _ in range(n)]
    rhs_flooded = [(b[i] - (dec_vuln[i] + smudge[i])) % q for i in range(n)]
    recovered_flooded = solve_linear_mod(negacyclic_matrix(a, q), rhs_flooded, q)
    assert recovered_flooded != s_secret

    print(
        f"c517_fhe_ckks_ind_cpad_approximate_key_recovery: recovered all {n} coefficients of RLWE "
        f"secret key in Z_{q}[x]/(x^{n}+1) in 1 query; noise-flooding defeats PASS"
    )
    return {"challenge": "C517", "n": n, "q": q, "status": "PASS"}


if __name__ == "__main__":
    main()
