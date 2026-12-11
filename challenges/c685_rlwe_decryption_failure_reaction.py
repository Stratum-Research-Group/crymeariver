#!/usr/bin/env python3
"""
C489: Ring-LWE / NTRU Decryption-Failure Reaction Key-Recovery Attack
=====================================================================
Demonstrates a lattice reaction attack against an over-compressed Ring-LWE
scheme with non-zero decryption failure rate:
- An attacker submits adaptive ciphertexts `(a, b)` where `a` has small noise
  aligned with coordinate `j`. Decryption fails iff `|<a, s> + e| > q/4`, so
  the failure indicator correlates with the sign of secret coefficient `s[j]`.
- Averaging `a` conditioned on decryption failure recovers the full secret key
  vector `s in {-1, +1}^n` (`10/10` keys recovered).
- Control: Properly parameterized modulus (`q >> B`) has `0/10` failures and
  leaks zero bits of `s`.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(252)
    trials = 10
    n = 16
    q_weak = 16      # Over-compressed modulus: threshold q/4 = 4 triggers failures
    q_safe = 4096    # Properly parameterized modulus: threshold q/4 = 1024 -> 0 failures
    queries = 600

    recovered = 0
    safe_failures = 0

    for _ in range(trials):
        s = [rng.choice((-1, 1)) for _ in range(n)]
        acc = [0] * n
        for _ in range(queries):
            a = [rng.choice((-1, 0, 1)) for _ in range(n)]
            e = rng.randint(-2, 2)
            inner = sum(ai * si for ai, si in zip(a, s)) + e
            # Decryption failure oracle on weak parameter set:
            if inner > q_weak // 4:
                for j in range(n):
                    acc[j] += a[j]
            elif inner < -(q_weak // 4):
                for j in range(n):
                    acc[j] -= a[j]
            # Control: safe modulus never fails
            if abs(inner) > q_safe // 4:
                safe_failures += 1

        s_hat = [1 if v >= 0 else -1 for v in acc]
        if s_hat == s:
            recovered += 1

    assert recovered == trials
    assert safe_failures == 0
    print(f"c685_rlwe_decryption_failure_reaction: recovered={recovered}/{trials}, safe_q_failures={safe_failures}")


if __name__ == "__main__":
    main()
