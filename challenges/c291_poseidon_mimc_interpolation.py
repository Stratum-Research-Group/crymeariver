#!/usr/bin/env python3
"""
C291: Poseidon / MiMC Reduced-Round Algebraic Low-Degree Interpolation Attack
=============================================================================
Demonstrates algebraic interpolation cryptanalysis on reduced-round ZK-friendly
hashes (MiMC / Poseidon with x^3 S-box over F_p):
- A 2-round MiMC permutation `E(x) = ((x + k + c_1)^3 + k + c_2)^3 + k` has
  exact algebraic degree `d = 3^2 = 9`. Querying `d + 1 = 10` input-output
  pairs lets an attacker interpolate the exact univariate polynomial over `F_p`
  via Lagrange interpolation and predict unseen outputs without knowing `k`
  (`5/5` exact predictions).
- Control: 8-round MiMC (`d = 3^8 = 6561`) cannot be interpolated from 10
  points (`0/5` predictions).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P = 65537  # Prime field F_65537


def mimc_encrypt(x: int, key: int, rounds: int, rcs: list[int]) -> int:
    s = x % P
    for r in range(rounds):
        s = pow((s + key + rcs[r]) % P, 3, P)
    return (s + key) % P


def lagrange_eval(xs: list[int], ys: list[int], x_target: int) -> int:
    acc = 0
    k = len(xs)
    for i in range(k):
        num, den = 1, 1
        xi = xs[i]
        for j in range(k):
            if i != j:
                num = (num * (x_target - xs[j])) % P
                den = (den * (xi - xs[j])) % P
        acc = (acc + ys[i] * num * pow(den, -1, P)) % P
    return acc


def main():
    rng = seeded_rng(291)
    trials = 5
    rcs = [rng.randrange(1, P) for _ in range(8)]
    predicted_2r = 0
    predicted_8r_ctrl = 0

    for _ in range(trials):
        key = rng.randrange(1, P)
        xs = list(range(1, 11))  # d + 1 = 10 queries for degree-9 (2-round) MiMC
        x_test = rng.randrange(100, P - 1)

        ys_2r = [mimc_encrypt(x, key, 2, rcs) for x in xs]
        if lagrange_eval(xs, ys_2r, x_test) == mimc_encrypt(x_test, key, 2, rcs):
            predicted_2r += 1

        ys_8r = [mimc_encrypt(x, key, 8, rcs) for x in xs]
        if lagrange_eval(xs, ys_8r, x_test) == mimc_encrypt(x_test, key, 8, rcs):
            predicted_8r_ctrl += 1

    assert predicted_2r == trials
    assert predicted_8r_ctrl == 0
    print(f"c291_poseidon_mimc_interpolation: predicted_2r={predicted_2r}/{trials}, full_8r_ctrl={predicted_8r_ctrl}/{trials}")


if __name__ == "__main__":
    main()
