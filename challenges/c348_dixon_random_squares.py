#!/usr/bin/env python3
"""
C348: Dixon's Random Squares Factoring Attack
=============================================
Finds B-smooth relations `x^2 ≡ prod(p_i^{e_i}) (mod N)` over a small factor
base `B = {2, 3, ..., 61}`, solves the GF(2) exponent nullspace to combine
relations into `X^2 ≡ Y^2 (mod N)`, and extracts non-trivial factors via
`gcd(X - Y, N)`:
- Attack: `10/10` 28-bit semiprimes factored via Dixon's method.
- Control: Prime moduli yield `0/10` non-trivial factors.

Primitive : dixon random squares
Technique : C348: Dixon's Random Squares Factoring Attack
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c348_dixon_random_squares.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

_RNG = seeded_rng(172)
FACTOR_BASE = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61]


def is_prime_small(n: int) -> bool:
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n == p:
            return True
        if n % p == 0:
            return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = pow(x, 2, n)
            if x == n - 1:
                break
        else:
            return False
    return True


def rand_prime(bits: int) -> int:
    while True:
        c = _RNG.getrandbits(bits) | (1 << (bits - 1)) | 1
        if is_prime_small(c):
            return c


def trial_smooth(val: int) -> list[int] | None:
    if val == 0:
        return None
    exps = [0] * len(FACTOR_BASE)
    rem = val
    for i, p in enumerate(FACTOR_BASE):
        while rem % p == 0:
            rem //= p
            exps[i] += 1
    return exps if rem == 1 else None


def dixon_factor(n: int, max_rels: int = 24) -> tuple[int, int] | None:
    if is_prime_small(n):
        return None
    rels = []
    start = math.isqrt(n) + 1
    x = start
    while len(rels) < max_rels and x < start + 40000:
        r = (x * x) % n
        exps = trial_smooth(r)
        if exps is not None:
            mask = 0
            for i, e in enumerate(exps):
                if e & 1:
                    mask |= 1 << i
            rels.append((x, exps, mask))
        x += 1

    # GF(2) Gaussian elimination tracking combination bitmasks
    basis = {}
    for idx, (_, _, mask) in enumerate(rels):
        comb = 1 << idx
        m = mask
        while m:
            lsb = m & -m
            if lsb in basis:
                bm, bc = basis[lsb]
                m ^= bm
                comb ^= bc
            else:
                basis[lsb] = (m, comb)
                break
        else:
            # Nullspace vector found: combine relations in `comb`
            X = 1
            tot_exp = [0] * len(FACTOR_BASE)
            for j in range(len(rels)):
                if (comb >> j) & 1:
                    X = (X * rels[j][0]) % n
                    for k in range(len(FACTOR_BASE)):
                        tot_exp[k] += rels[j][1][k]
            Y = 1
            for k, p in enumerate(FACTOR_BASE):
                Y = (Y * pow(p, tot_exp[k] // 2, n)) % n
            g = math.gcd(X - Y, n)
            if 1 < g < n:
                return g, n // g
    return None


def main():
    trials = 10
    factored = 0
    prime_ctrl = 0

    for _ in range(trials):
        p = rand_prime(14)
        q = rand_prime(14)
        while q == p:
            q = rand_prime(14)
        n = p * q
        res = dixon_factor(n)
        if res is not None and res[0] * res[1] == n:
            factored += 1

        pr = rand_prime(28)
        if dixon_factor(pr) is not None:
            prime_ctrl += 1

    print(
        f"c348_dixon_random_squares: factored={factored}/{trials} (28-bit), "
        f"prime_ctrl={prime_ctrl}/{trials}"
    )
    assert factored == trials
    assert prime_ctrl == 0
    return {"factored": factored, "prime_ctrl": prime_ctrl}


if __name__ == "__main__":
    main()
