#!/usr/bin/env python3
"""
C375: Ring-LWE Cyclic (`X^n - 1`) vs. Negacyclic (`X^n + 1`) Evaluation Leak
============================================================================
Demonstrates why Ring-LWE / ML-KEM uses the cyclotomic ring `Z_q[X]/(X^n + 1)`
rather than the cyclic ring `Z_q[X]/(X^n - 1)`:
- Because `X = 1` is a root of `X^n - 1`, evaluating `b(1) = a(1) * s(1) (mod q)`
  in the cyclic ring immediately leaks the secret coefficient sum
  `s(1) = sum(s_i) mod q` (`10/10` exact leaks).
- Control: In the negacyclic ring `Z_q[X]/(X^n + 1)`, `X = 1` is NOT a root
  (`1^n + 1 = 2 != 0`), so `b(1) / a(1) mod q` does NOT equal `s(1)` (`0/10`).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 3329


def poly_mul(a: list[int], b: list[int], *, negacyclic: bool) -> list[int]:
    n = len(a)
    out = [0] * n
    for i in range(n):
        for j in range(n):
            k = i + j
            if k < n:
                out[k] = (out[k] + a[i] * b[j]) % Q
            else:
                sign = -1 if negacyclic else 1
                out[k - n] = (out[k - n] + sign * a[i] * b[j]) % Q
    return out


def main():
    rng = seeded_rng(375)
    trials = 10
    n = 16
    leaked_cyclic = 0
    leaked_negacyclic = 0

    for _ in range(trials):
        a = [rng.randrange(1, Q) for _ in range(n)]
        while sum(a) % Q == 0:
            a[0] = (a[0] + 1) % Q
        s = [rng.choice((-1, 0, 1)) % Q for _ in range(n)]
        s_sum = sum(s) % Q
        a_sum_inv = pow(sum(a) % Q, -1, Q)

        # Cyclic X^n - 1: b(1) / a(1) == s(1) mod Q!
        b_cyc = poly_mul(a, s, negacyclic=False)
        if (sum(b_cyc) * a_sum_inv) % Q == s_sum:
            leaked_cyclic += 1

        # Control: Negacyclic X^n + 1: X=1 is not a root -> b(1)/a(1) != s(1)
        b_neg = poly_mul(a, s, negacyclic=True)
        if (sum(b_neg) * a_sum_inv) % Q == s_sum:
            leaked_negacyclic += 1

    assert leaked_cyclic == trials
    assert leaked_negacyclic == 0
    print(f"c375_ring_lwe_cyclic_eval_leak: leaked_cyclic={leaked_cyclic}/{trials}, negacyclic_ctrl={leaked_negacyclic}/{trials}")


if __name__ == "__main__":
    main()
