#!/usr/bin/env python3
"""
C492: FHE (CKKS) Approximate-Decryption Key Recovery (Li-Micciancio EUROCRYPT'21)
================================================================================
Demonstrates the Li-Micciancio (2021) passive key-recovery attack on CKKS
approximate homomorphic encryption:
- Decrypting a ciphertext `(a, b = <a, s> + m + e mod q)` returns `m' = m + e`
  directly. Knowing `m`, the attacker extracts the exact LWE error `e = m' - m`,
  turning noisy LWE samples into exact noiseless linear equations `<a, s> == b - m - e (mod q)`
  and solving for the secret key `s` via Gaussian elimination (`10/10` keys recovered).
- Control: Noise flooding (adding fresh large smudging noise before returning
  `m'`) hides `e` and prevents exact linear recovery (`0/10`).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 65537  # Prime modulus for exact Gaussian elimination


def solve_linear_mod(mat: list[list[int]], rhs: list[int], q: int = Q) -> list[int] | None:
    n = len(rhs)
    a = [row[:] + [rhs[i] % q] for i, row in enumerate(mat)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if a[r][col] % q != 0:
                piv = r
                break
        if piv is None:
            return None
        a[col], a[piv] = a[piv], a[col]
        inv = pow(a[col][col], -1, q)
        a[col] = [(v * inv) % q for v in a[col]]
        for r in range(n):
            if r != col and a[r][col] != 0:
                f = a[r][col]
                a[r] = [(a[r][c] - f * a[col][c]) % q for c in range(n + 1)]
    return [a[i][n] for i in range(n)]


def main():
    rng = seeded_rng(283)
    trials = 10
    n = 8
    recovered_raw = 0
    recovered_flooded = 0

    for _ in range(trials):
        s = [rng.randrange(0, Q) for _ in range(n)]
        mat, rhs_raw, rhs_flood = [], [], []
        for _ in range(n):
            a = [rng.randrange(0, Q) for _ in range(n)]
            m = rng.randrange(0, 1000)
            e = rng.randint(-5, 5)
            b = (sum(ai * si for ai, si in zip(a, s)) + m + e) % Q
            # Raw CKKS decryption leaks m' = m + e -> attacker recovers exact e = m' - m
            m_dec_raw = (m + e) % Q
            rhs_raw.append((b - m_dec_raw) % Q)
            # Control: noise flooding adds fresh smudging noise e_flood
            e_flood = rng.randint(-5000, 5000) or 1
            m_dec_flood = (m + e + e_flood) % Q
            rhs_flood.append((b - m_dec_flood) % Q)
            mat.append(a)

        if solve_linear_mod(mat, rhs_raw) == s:
            recovered_raw += 1
        if solve_linear_mod(mat, rhs_flood) == s:
            recovered_flooded += 1

    assert recovered_raw == trials
    assert recovered_flooded == 0
    print(f"c492_ckks_li_micciancio_key_recovery: recovered={recovered_raw}/{trials}, noise_flood_ctrl={recovered_flooded}/{trials}")


if __name__ == "__main__":
    main()
