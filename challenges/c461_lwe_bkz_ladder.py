#!/usr/bin/env python3
"""
C461: LWE / SIS Scaling Ladder with fpylll BKZ (n = 20, 30, 40; q = 3329).
Uses Kannan primal uSVP embedding + BKZ-20, plus a large-noise negative control (0/5).

Primitive : lwe bkz ladder
Technique : C461: LWE / SIS Scaling Ladder with fpylll BKZ (n = 20, 30, 40; q = 3329).
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c461_lwe_bkz_ladder.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"

import random
import time

try:
    from fpylll import BKZ, IntegerMatrix, LLL
    _HAS_FPYLLL = True
except ImportError:
    _HAS_FPYLLL = False


def solve_lwe_bkz(n: int, m: int, q: int, sigma_bound: int, seed: int) -> bool:
    rng = random.Random(seed)
    s = [rng.randint(-sigma_bound, sigma_bound) for _ in range(n)]
    A = [[rng.randrange(0, q) for _ in range(n)] for _ in range(m)]
    e = [rng.randint(-sigma_bound, sigma_bound) for _ in range(m)]
    b = [(sum(A[i][j] * s[j] for j in range(n)) + e[i]) % q for i in range(m)]

    # Kannan primal uSVP lattice of dimension m + n + 1
    dim = m + n + 1
    L = IntegerMatrix(dim, dim)
    for i in range(m):
        L[i, i] = q
    for j in range(n):
        L[m + j, m + j] = 1
        for i in range(m):
            L[m + j, i] = A[i][j]
    for i in range(m):
        L[m + n, i] = b[i]
    L[m + n, m + n] = 1

    LLL.reduction(L)
    if n >= 30:
        BKZ.reduction(L, BKZ.Param(block_size=20))

    for row in L:
        if abs(row[m + n]) == 1:
            sign = 1 if row[m + n] > 0 else -1
            s_cand = [(-sign * int(row[m + j])) for j in range(n)]
            if s_cand == s:
                return True
    return False


def main():
    if not _HAS_FPYLLL:
        print("C461 LWE BKZ Ladder: skipped (fpylll not installed)")
        return {'skipped': True}
    import sys
    q = 3329
    dims = ((20, 40),) if "--fast" in sys.argv else ((20, 40), (30, 60), (40, 80))
    for n, m in dims:
        t0 = time.perf_counter()
        ok = sum(1 for t in range(5) if solve_lwe_bkz(n, m, q, 1, 2026 + t))
        ms = (time.perf_counter() - t0) * 1000
        print(f"C461 LWE BKZ-20 (n={n}, q={q}, sigma=1): {ok}/5 recovered ({ms:.1f} ms)")

    # Negative control: large noise (sigma=200)
    t0 = time.perf_counter()
    ctrl_ok = sum(1 for t in range(5) if solve_lwe_bkz(20, 40, q, 200, 3000 + t))
    ms = (time.perf_counter() - t0) * 1000
    assert ctrl_ok == 0
    print(f"C461 LWE Large-Noise Control (n=20, sigma=200): {ctrl_ok}/5 recovered ({ms:.1f} ms)")

    # Dual Attack (Paper 3: formal-math/lattices/PaperDefs/P03.lean)
    # Find short dual vector v with v^T A = 0 (mod q), then test |<v, b> mod q| < q/4
    import random
    t0 = time.perf_counter()
    rng_d = random.Random(4040)
    n_d, m_d = 12, 24
    dual_trials = 50
    dual_lwe_hits, dual_unif_hits = 0, 0
    for _ in range(dual_trials):
        A = [[rng_d.randrange(q) for _ in range(n_d)] for _ in range(m_d)]
        s = [rng_d.randrange(q) for _ in range(n_d)]
        e = [rng_d.choice([-1, 0, 1]) for _ in range(m_d)]
        b = [(sum(A[i][j] * s[j] for j in range(n_d)) + e[i]) % q for i in range(m_d)]
        u = [rng_d.randrange(q) for _ in range(m_d)]
        # Build dual lattice basis: rows of [q*I_n | 0] and [A | I_m] -> LLL gives short v in last m_d coords with v^T A = 0 (mod q)
        W = q
        L = IntegerMatrix(n_d + m_d, n_d + m_d)
        for i in range(n_d):
            L[i, i] = q * W
        for i in range(m_d):
            for j in range(n_d):
                L[n_d + i, j] = A[i][j] * W
            L[n_d + i, n_d + i] = 1
        LLL.reduction(L)
        v = None
        for r in range(n_d + m_d):
            if all(L[r, j] == 0 for j in range(n_d)) and any(L[r, n_d + i] != 0 for i in range(m_d)):
                v = [int(L[r, n_d + i]) for i in range(m_d)]
                break
        if v is not None:
            val_b = sum(v[i] * b[i] for i in range(m_d)) % q
            val_b = val_b - q if val_b > q // 2 else val_b
            val_u = sum(v[i] * u[i] for i in range(m_d)) % q
            val_u = val_u - q if val_u > q // 2 else val_u
            if abs(val_b) < q // 32:
                dual_lwe_hits += 1
            if abs(val_u) < q // 32:
                dual_unif_hits += 1
    ms = (time.perf_counter() - t0) * 1000
    assert dual_lwe_hits >= 40 and dual_unif_hits <= 10, f"Dual attack separation weak: {dual_lwe_hits}/{dual_trials} vs {dual_unif_hits}/{dual_trials}"
    print(f"C461 LWE Dual Attack (n={n_d}, m={m_d}, q={q}): lwe_dist={dual_lwe_hits}/{dual_trials}, unif_ctrl={dual_unif_hits}/{dual_trials} ({ms:.1f} ms)")


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
