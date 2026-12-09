#!/usr/bin/env python3
"""
C386: Shamir Secret Sharing Degenerate Zero-Slope Polynomial (`a_1 = 0`) Leak
=============================================================================
Demonstrates why Shamir `(2, n)` secret sharing MUST sample uniform random
non-zero higher-degree coefficients:
- If a buggy dealer sets `a_1 = 0` (`f(x) = S + 0*x`), then *any single share*
  `y_1 = f(1) == S` leaks the entire secret directly (`20/20` leaked from
  `t - 1 = 1` share).
- Control: Uniform random `a_1 in [1, Q - 1]` ensures `y_1 = S + a_1 mod Q`
  is uniformly distributed and leaks `0` bits from 1 share (`0/20`).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 4611686018427385619


def main():
    rng = seeded_rng(386)
    trials = 20
    leaked_deg0 = 0
    leaked_proper = 0

    for _ in range(trials):
        secret = rng.randrange(2, Q - 1)
        # Degenerate a_1 = 0: single share y_1 == secret!
        y1_bad = (secret + 0 * 1) % Q
        if y1_bad == secret:
            leaked_deg0 += 1

        # Control: uniform random a_1 != 0 -> single share y_1 != secret
        a1 = rng.randrange(1, Q - 1)
        y1_good = (secret + a1 * 1) % Q
        if y1_good == secret:
            leaked_proper += 1

    assert leaked_deg0 == trials
    assert leaked_proper == 0
    print(f"c386_shamir_degenerate_zero_slope: leaked_deg0={leaked_deg0}/{trials}, proper_rand_coeff_ctrl={leaked_proper}/{trials}")


if __name__ == "__main__":
    main()
