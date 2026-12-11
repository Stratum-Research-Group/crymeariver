#!/usr/bin/env python3
"""
C689: Learning With Rounding (LWR / Saber) Insufficient Rounding-Noise Recovery
===============================================================================
Demonstrates why Learning With Rounding (`b = floor((p/q) * <a, s> mod q)`)
requires a sufficient modulus ratio `q / p`:
- When `p == q` (zero bits dropped by rounding), LWR collapses to noiseless
  linear equations `<a, s> == b (mod q)`, allowing exact Gaussian elimination
  recovery of `s` (`10/10` recovered).
- Control: Proper LWR rounding ratio (`q = 65537, p = 256`, dropping ~8 bits
  of rounding noise) defeats exact linear recovery (`0/10`).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c492_ckks_li_micciancio_key_recovery import Q, solve_linear_mod


def main():
    rng = seeded_rng(359)
    trials = 10
    n = 6
    recovered_no_round = 0
    recovered_proper_lwr = 0

    for _ in range(trials):
        s = [rng.randrange(0, Q) for _ in range(n)]
        mat, rhs_weak, rhs_lwr = [], [], []
        for _ in range(n):
            a = [rng.randrange(0, Q) for _ in range(n)]
            dot = sum(ai * si for ai, si in zip(a, s)) % Q
            # Weak: p == q (no rounding noise)
            rhs_weak.append(dot)
            # Control: proper LWR drops bottom 8 bits (p = 256, rescaled back to q)
            b_rounded = ((dot * 256) // Q) * (Q // 256)
            rhs_lwr.append(b_rounded % Q)
            mat.append(a)

        if solve_linear_mod(mat, rhs_weak, Q) == s:
            recovered_no_round += 1
        if solve_linear_mod(mat, rhs_lwr, Q) == s:
            recovered_proper_lwr += 1

    assert recovered_no_round == trials
    assert recovered_proper_lwr == 0
    print(f"c689_lwr_rounding_noise_recovery: recovered_no_round={recovered_no_round}/{trials}, proper_lwr_ctrl={recovered_proper_lwr}/{trials}")


if __name__ == "__main__":
    main()
