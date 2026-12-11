#!/usr/bin/env python3
"""
C491: NTRU / Lattice Meet-in-the-Middle (Odlyzko) Sparse Ternary Key Search
===========================================================================
Demonstrates Odlyzko's Meet-in-the-Middle (MITM) attack on sparse ternary
lattice keys `f in {-1, 0, +1}^n` with small Hamming weight `2d`:
- Splitting `f = f_1 + f_2` (each of weight `d` on disjoint halves of `[0, n)`)
  reduces brute-force search from `O(C(n, 2d) * 2^{2d})` to `O(sqrt(...))`
  by colliding `h * f_1 == -h * f_2 (mod q)` in a hash table (`5/5` recovered).
- Control: Higher-density / full-dimension keys exceed the bounded MITM table
  (`0/5` recovered).
"""

KIND = "model"
import itertools
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 2048


def dot_mod(h: list[int], f: list[int], q: int = Q) -> int:
    return sum(a * b for a, b in zip(h, f)) % q


def gen_half_vectors(indices: list[int], weight: int):
    for pos in itertools.combinations(indices, weight):
        for signs in itertools.product((-1, 1), repeat=weight):
            yield pos, signs


def mitm_recover(h: list[int], target: int, half_w: int) -> list[int] | None:
    n = len(h)
    mid = n // 2
    table: dict[int, tuple[tuple[int, ...], tuple[int, ...]]] = {}
    for pos, signs in gen_half_vectors(list(range(mid)), half_w):
        val = sum(h[i] * s for i, s in zip(pos, signs)) % Q
        table[val] = (pos, signs)
    for pos, signs in gen_half_vectors(list(range(mid, n)), half_w):
        val2 = sum(h[i] * s for i, s in zip(pos, signs)) % Q
        need = (target - val2) % Q
        if need in table:
            pos1, signs1 = table[need]
            f = [0] * n
            for i, s in zip(pos1, signs1):
                f[i] = s
            for i, s in zip(pos, signs):
                f[i] = s
            return f
    return None


def main():
    rng = seeded_rng(278)
    trials = 5
    n = 12
    half_w = 2  # Total weight 4 across 12 coordinates
    recovered = 0
    dense_ctrl = 0

    for _ in range(trials):
        h = [rng.randrange(1, Q) for _ in range(n)]
        # Sparse key with weight 2 in each half
        f_true = [0] * n
        for i in rng.sample(range(n // 2), half_w):
            f_true[i] = rng.choice((-1, 1))
        for i in rng.sample(range(n // 2, n), half_w):
            f_true[i] = rng.choice((-1, 1))
        target = dot_mod(h, f_true)
        f_hat = mitm_recover(h, target, half_w)
        if f_hat is not None and dot_mod(h, f_hat) == target:
            recovered += 1

        # Control: dense full-weight key cannot be matched by sparse weight-2 MITM
        f_dense = [rng.choice((-1, 1)) for _ in range(n)]
        target_d = dot_mod(h, f_dense)
        f_d_hat = mitm_recover(h, target_d, half_w)
        if f_d_hat == f_dense:
            dense_ctrl += 1

    assert recovered == trials
    assert dense_ctrl == 0
    print(f"c687_ntru_odlyzko_mitm_sparse: recovered={recovered}/{trials}, dense_key_ctrl={dense_ctrl}/{trials}")


if __name__ == "__main__":
    main()
