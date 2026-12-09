#!/usr/bin/env python3
"""
C289: Code-Based Cryptography (McEliece) Prange Information-Set Decoding (ISD)
==============================================================================
Demonstrates Prange's (1962) Information-Set Decoding (ISD) over F_2 for
syndrome decoding `s = H * e^T`:
- Given a random binary parity-check matrix `H` of size `r x n` (`r = 12, n = 24`)
  and a low-weight error vector `e` (`wt(e) = 2`), Prange ISD picks random
  `r`-column subsets `I`, inverts `H_I` over `GF(2)`, and checks if `H_I^{-1} * s`
  has weight `<= t` (all errors fell inside `I`), recovering `e` (`5/5` decoded).
- Control: High-weight error (`wt(e) = 8`) cannot be decoded as weight `<= 2`
  within bounded ISD iterations (`0/5`).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def gf2_solve(mat: list[list[int]], rhs: list[int]) -> list[int] | None:
    r = len(rhs)
    a = [row[:] + [rhs[i]] for i, row in enumerate(mat)]
    for col in range(r):
        piv = None
        for row in range(col, r):
            if a[row][col] == 1:
                piv = row
                break
        if piv is None:
            return None
        a[col], a[piv] = a[piv], a[col]
        for row in range(r):
            if row != col and a[row][col] == 1:
                a[row] = [x ^ y for x, y in zip(a[row], a[col])]
    return [a[i][r] for i in range(r)]


def syndrome(h: list[list[int]], e: list[int]) -> list[int]:
    return [sum(row[j] & e[j] for j in range(len(e))) & 1 for row in h]


def prange_isd(h: list[list[int]], s: list[int], t: int, rng, max_iters: int = 300) -> list[int] | None:
    r, n = len(h), len(h[0])
    cols = list(range(n))
    for _ in range(max_iters):
        chosen = rng.sample(cols, r)
        sub = [[h[row][c] for c in chosen] for row in range(r)]
        sol = gf2_solve(sub, s)
        if sol is not None and sum(sol) <= t:
            e = [0] * n
            for c, val in zip(chosen, sol):
                e[c] = val
            return e
    return None


def main():
    rng = seeded_rng(289)
    trials = 5
    r, n, t_low = 12, 24, 2
    decoded = 0
    high_wt_ctrl = 0

    for _ in range(trials):
        h = [[rng.randrange(2) for _ in range(n)] for _ in range(r)]
        # Low-weight error (wt = 2)
        e_low = [0] * n
        for pos in rng.sample(range(n), t_low):
            e_low[pos] = 1
        s_low = syndrome(h, e_low)
        e_hat = prange_isd(h, s_low, t_low, rng)
        if e_hat is not None and syndrome(h, e_hat) == s_low and sum(e_hat) <= t_low:
            decoded += 1

        # Control: high-weight error (wt = 8) decoded with t = 2 fails to recover e_high
        e_high = [0] * n
        for pos in rng.sample(range(n), 8):
            e_high[pos] = 1
        s_high = syndrome(h, e_high)
        e_ctrl = prange_isd(h, s_high, t_low, rng, max_iters=50)
        if e_ctrl == e_high:
            high_wt_ctrl += 1

    assert decoded == trials
    assert high_wt_ctrl == 0
    print(f"c289_mceliece_prange_isd: decoded={decoded}/{trials}, high_weight_ctrl={high_wt_ctrl}/{trials}")


if __name__ == "__main__":
    main()
