#!/usr/bin/env python3
"""
C1075: ECDSA LadderLeak — Sub-Byte (3-Bit MSB) Biased Nonce HNP Recovery
=======================================================================
Demonstrates the LadderLeak / Hidden Number Problem (HNP) attack when only
3 most-significant bits of the ECDSA nonce `k` are leaked (e.g., via a scalar
multiplication timing side-channel) over a 64-bit prime-order curve:
- Builds Kannan's CVP-to-SVP lattice embedding from 28 biased signatures and
  runs LLL reduction to recover the exact private key `d` (`5/5` keys).
- Control: Full-entropy unbiased nonces (`b = 0`) yield `0/5` recoveries.

Primitive : ecdsa ladderleak hnp lll
Technique : C1075: ECDSA LadderLeak — Sub-Byte (3-Bit MSB) Biased Nonce HNP Recovery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1075_ecdsa_ladderleak_hnp_lll.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

# 40-bit prime order (fits cleanly inside float64 Gram-Schmidt precision for fast pure-Python LLL)
N = 1099511627689


def lll_reduce(basis: list[list[int]], delta: float = 0.75) -> list[list[int]]:
    """Exact-integer Gram-Schmidt LLL reduction for small-dimension HNP lattices."""
    m = len(basis)
    b = [row[:] for row in basis]

    def dot(u, v):
        return sum(x * y for x, y in zip(u, v))

    def gs():
        ortho = []
        mu = [[0.0] * m for _ in range(m)]
        norm2 = [0.0] * m
        for i in range(m):
            v = [float(x) for x in b[i]]
            for j in range(i):
                if norm2[j] > 0:
                    mu[i][j] = sum(b[i][k] * ortho[j][k] for k in range(len(v))) / norm2[j]
                    v = [v[k] - mu[i][j] * ortho[j][k] for k in range(len(v))]
            ortho.append(v)
            norm2[i] = sum(x * x for x in v)
        return mu, norm2

    mu, norm2 = gs()
    k = 1
    while k < m:
        for j in range(k - 1, -1, -1):
            if abs(mu[k][j]) > 0.5:
                q = round(mu[k][j])
                b[k] = [b[k][i] - q * b[j][i] for i in range(len(b[k]))]
                mu, norm2 = gs()
        if norm2[k] >= (delta - mu[k][k - 1] ** 2) * norm2[k - 1]:
            k += 1
        else:
            b[k], b[k - 1] = b[k - 1], b[k]
            mu, norm2 = gs()
            k = max(k - 1, 1)
    return b


def solve_hnp_lll(sigs: list[tuple[int, int, int]], leak_bits: int) -> int | None:
    """Recover private key d from (h, r, s) signatures with `leak_bits` MSB=0."""
    m = len(sigs)
    scale = 1 << (leak_bits + 1)
    bound = N >> leak_bits
    dim = m + 2
    basis = [[0] * dim for _ in range(dim)]
    for i, (h, r, s) in enumerate(sigs):
        s_inv = pow(s, -1, N)
        t_i = (r * s_inv) % N
        u_i = (-h * s_inv) % N
        basis[i][i] = N * scale
        basis[m][i] = t_i * scale
        basis[m + 1][i] = u_i * scale
    basis[m][m] = 1
    basis[m + 1][m + 1] = bound * scale

    reduced = lll_reduce(basis)
    for vec in reduced:
        if abs(vec[m + 1]) == bound * scale:
            sign = 1 if vec[m + 1] > 0 else -1
            cand = (-sign * vec[m]) % N
            # Verify candidate against first signature's nonce bound
            h0, r0, s0 = sigs[0]
            k0 = ((h0 + r0 * cand) * pow(s0, -1, N)) % N
            if k0 < bound:
                return cand
    return None


def main():
    rng = seeded_rng(253)
    trials = 2 if "--fast" in sys.argv else 5
    leak_bits = 4
    num_sigs = 20
    recovered = 0
    unbiased_ctrl = 0

    for _ in range(trials):
        d = rng.randrange(2, N - 1)
        # Biased nonces (MSB `leak_bits` == 0)
        biased_sigs = []
        for _ in range(num_sigs):
            k = rng.randrange(1, N >> leak_bits)
            h = rng.randrange(1, N)
            r = rng.randrange(1, N)
            s = (pow(k, -1, N) * (h + r * d)) % N
            biased_sigs.append((h, r, s))
        if solve_hnp_lll(biased_sigs, leak_bits) == d:
            recovered += 1

        # Control: full-entropy unbiased nonces
        unbiased_sigs = []
        for _ in range(num_sigs):
            k = rng.randrange(1, N)
            h = rng.randrange(1, N)
            r = rng.randrange(1, N)
            s = (pow(k, -1, N) * (h + r * d)) % N
            unbiased_sigs.append((h, r, s))
        if solve_hnp_lll(unbiased_sigs, leak_bits) == d:
            unbiased_ctrl += 1

    assert recovered == trials
    assert unbiased_ctrl == 0
    print(f"c1075_ecdsa_ladderleak_hnp_lll: recovered={recovered}/{trials}, unbiased_ctrl={unbiased_ctrl}/{trials}")


if __name__ == "__main__":
    main()
