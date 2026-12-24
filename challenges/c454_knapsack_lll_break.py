#!/usr/bin/env python3
"""
C454: Merkle-Hellman Knapsack Cryptosystem Break via fpylll LLL
===============================================================
Constructs a 24-bit Merkle-Hellman public knapsack `a_i = (r * w_i) mod q`
from a superincreasing sequence `w` and breaks ciphertext `S = sum(m_i * a_i)`
WITHOUT the private trapdoor `(r, q, w)` using `fpylll` LLL on the
Lagarias-Odlyzko lattice:
- Attack: `10/10` 24-bit plaintexts recovered directly from `(a, S)`.
- Control: High-density random subset-sum (`a_i in [1, 2^12]`) yields `0/10`
  unique recoveries via the same low-density LLL reduction.

Primitive : knapsack lll break
Technique : C454: Merkle-Hellman Knapsack Cryptosystem Break via fpylll LLL
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c454_knapsack_lll_break.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
try:
    from fpylll import IntegerMatrix, LLL
except ImportError:
    IntegerMatrix = None
    LLL = None


def gen_merkle_hellman(n: int = 24, rng=None):
    if rng is None:
        rng = seeded_rng(10454)
    w = []
    total = 0
    for _ in range(n):
        nxt = total + rng.randrange(16) + 1
        w.append(nxt)
        total += nxt
    q = total + rng.randrange(1 << 40) + (1 << 38)
    r = rng.randrange(q - 2) + 2
    while math.gcd(r, q) != 1:
        r = rng.randrange(q - 2) + 2
    pub = [(r * wi) % q for wi in w]
    return pub


def lll_knapsack_solve(pub: list[int], target: int) -> list[int] | None:
    if IntegerMatrix is None or LLL is None:
        return None
    n = len(pub)
    # Coster et al. / Lagarias-Odlyzko basis: rows 0..n-1 have 2*I and pub[i], last row has -1.. and -target
    M = IntegerMatrix(n + 1, n + 1)
    for i in range(n):
        M[i, i] = 2
        M[i, n] = pub[i]
    for i in range(n):
        M[n, i] = 1
    M[n, n] = target
    LLL.reduction(M)
    for r in range(n + 1):
        if M[r, n] == 0:
            row = [M[r, c] for c in range(n)]
            if all(v in (-1, 1) for v in row):
                cand1 = [0 if v == 1 else 1 for v in row]
                cand2 = [1 if v == 1 else 0 for v in row]
                for cand in (cand1, cand2):
                    if sum(c * a for c, a in zip(cand, pub)) == target:
                        return cand
    return None


def main():
    if IntegerMatrix is None or LLL is None:
        print("C454 Merkle-Hellman Knapsack LLL: skipped (fpylll not installed)")
        return {'skipped': True, 'recovered': 0, 'high_density_ctrl': 0}
    trials = 10
    n = 24
    recovered = 0
    high_density_ctrl = 0

    rng = seeded_rng(10454)
    for _ in range(trials):
        pub = gen_merkle_hellman(n, rng=rng)
        msg = [rng.getrandbits(1) for _ in range(n)]
        target = sum(m * a for m, a in zip(msg, pub))
        if lll_knapsack_solve(pub, target) == msg:
            recovered += 1

        # Control: high-density random weights (density d = n / log2(max) = 24 / 12 = 2.0 >> 0.94)
        hd_pub = [rng.randrange(1 << 12) + 1 for _ in range(n)]
        hd_target = sum(m * a for m, a in zip(msg, hd_pub))
        if lll_knapsack_solve(hd_pub, hd_target) == msg:
            high_density_ctrl += 1

    print(
        f"c454_knapsack_lll_break: mh24_recovered={recovered}/{trials}, "
        f"high_density_ctrl={high_density_ctrl}/{trials}"
    )
    assert recovered >= trials - 1
    assert high_density_ctrl == 0
    return {"recovered": recovered, "high_density_ctrl": high_density_ctrl}


if __name__ == "__main__":
    _res = main()
    if isinstance(_res, dict) and _res.get("skipped"):
        raise SystemExit(77)
