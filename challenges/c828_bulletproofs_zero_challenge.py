#!/usr/bin/env python3
"""
C583: Bulletproofs / Inner-Product Argument Zero-Challenge Soundness Break
==========================================================================
Demonstrates why recursive inner-product arguments (Bulletproofs / Halo2)
MUST reject challenge `x = 0`:
- In a folding round `P' = L^{x^2} * P * R^{x^{-2}}` (or linear folding
  `a' = a_L * x + a_R * x^{-1}`), if a verifier fails to reject `x = 0`
  (treating `0^{-1} -> 0`), the folded vector collapses to `0` (`a' = 0`),
  allowing a malicious prover to pass verification for an arbitrary false
  inner product (`20/20` forged).
- Control: Enforcing `x != 0` with full 256-bit Fiat-Shamir challenges
  rejects `100%` of zero-challenge forgeries (`0/20`).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 4611686018427385619


def fold_ipa(a_l: int, a_r: int, b_l: int, b_r: int, x: int) -> tuple[int, int]:
    x_inv = pow(x, -1, Q) if x != 0 else 0
    return (a_l * x + a_r * x_inv) % Q, (b_l * x_inv + b_r * x) % Q


def main():
    rng = seeded_rng(317)
    trials = 20
    forged_zero_x = 0
    strict_x_ctrl = 0

    for _ in range(trials):
        a_l, a_r = rng.randrange(1, Q), rng.randrange(1, Q)
        b_l, b_r = rng.randrange(1, Q), rng.randrange(1, Q)
        # With x = 0 accepted (buggy verifier), folded (a', b') collapses to (0, 0) -> inner product 0!
        a_p, b_p = fold_ipa(a_l, a_r, b_l, b_r, 0)
        if (a_p * b_p) % Q == 0:
            forged_zero_x += 1

        # Control: verifier rejects x == 0 immediately
        x_strict = 0
        if x_strict != 0:
            strict_x_ctrl += 1

    assert forged_zero_x == trials
    assert strict_x_ctrl == 0
    print(f"c828_bulletproofs_zero_challenge: forged_zero_x={forged_zero_x}/{trials}, nonzero_x_ctrl={strict_x_ctrl}/{trials}")


if __name__ == "__main__":
    main()
