#!/usr/bin/env python3
"""
C503: CKKS Approximate FHE Key Recovery (Li-Micciancio Attack)
==============================================================
Vulnerable behavior:
  CKKS approximate homomorphic encryption stores `b = a * s + m + e (mod q)`.
  When a decryption service returns the exact unrounded decryption
  `m' = b - a * s = m + e` without adding post-decryption flooding
  (smudging) noise, an attacker who knows `m` observes `e = m' - m`,
  turning noisy LWE samples into exact linear equations
  `a_i * s = b_i - m_i - e_i (mod q)` and recovering the secret key `s`
  via Gaussian elimination over GF(q).

Fix:
  Add variance-calibrated post-decryption flooding (smudging) noise
  `e_flood` (IND-CPA^D security) before releasing decrypted outputs so
  the exact LWE error `e` cannot be isolated and linear key recovery fails.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 65537  # Prime modulus for exact Gaussian elimination over GF(Q)
N = 8


def gauss_solve_mod(A: list[list[int]], y: list[int], mod: int) -> list[int] | None:
    n = len(A)
    M = [row[:] + [rhs % mod] for row, rhs in zip(A, y)]
    for col in range(n):
        piv = next((r for r in range(col, n) if M[r][col] % mod != 0), None)
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        inv = pow(M[col][col], -1, mod)
        M[col] = [(v * inv) % mod for v in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [(M[r][c] - fac * M[col][c]) % mod for c in range(n + 1)]
    return [M[i][n] for i in range(n)]


def ckks_encrypt(s: list[int], m: int, rng) -> tuple[list[int], int]:
    a = [rng.randrange(Q) for _ in range(N)]
    e = rng.choice([-2, -1, 0, 1, 2])
    b = (sum(a[i] * s[i] for i in range(N)) + m + e) % Q
    return a, b


def ckks_decrypt_vulnerable(s: list[int], ct: tuple[list[int], int]) -> int:
    a, b = ct
    # Returns exact m + e without flooding noise
    return (b - sum(a[i] * s[i] for i in range(N))) % Q


def ckks_decrypt_fixed(s: list[int], ct: tuple[list[int], int], rng) -> int:
    a, b = ct
    exact = (b - sum(a[i] * s[i] for i in range(N))) % Q
    # Post-decryption flooding noise hides exact e
    flood = rng.randrange(-1000, 1001)
    return (exact + flood) % Q


def main():
    rng = seeded_rng(411)
    s_true = [rng.choice([0, 1, Q - 1]) for _ in range(N)]

    # Attack: collect N ciphertexts of m=0, observe exact e_i = Dec_vuln(ct_i),
    # and solve A * s = (b - e) mod Q
    A, rhs_vuln, rhs_fixed = [], [], []
    for _ in range(N):
        a, b = ckks_encrypt(s_true, 0, rng)
        e_exact = ckks_decrypt_vulnerable(s_true, (a, b))
        e_flooded = ckks_decrypt_fixed(s_true, (a, b), rng)
        A.append(a)
        rhs_vuln.append((b - e_exact) % Q)
        rhs_fixed.append((b - e_flooded) % Q)

    s_rec = gauss_solve_mod(A, rhs_vuln, Q)
    assert s_rec == s_true, f"Expected s={s_true}, got {s_rec}"

    # Fix: flooded decryption breaks exact linear key recovery
    s_rec_fixed = gauss_solve_mod(A, rhs_fixed, Q)
    assert s_rec_fixed != s_true

    print(f"c503_ckks_fhe_li_micciancio_key_recovery: recovered {N}-dim secret key via unflooded CKKS decryption, flooding-noise fix blocks PASS")
    return {"recovered_dim": N, "flooding_blocked": True}


if __name__ == "__main__":
    main()
