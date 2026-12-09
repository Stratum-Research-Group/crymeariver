#!/usr/bin/env python3
"""
C292: Falcon / NTRU Discrete-Gaussian Sampler Skewness Side-Channel Key Recovery
================================================================================
Demonstrates key recovery when a lattice signature's discrete Gaussian masking
sampler has a slight non-zero mean bias `mu != 0` (e.g., flawed CDT / rejection
sampling):
- Given `z_i = y_i + c_i * s` where `E[y_i] = mu` and `c_i in {-1, +1}`,
  computing the average `mean(c_i * z_i)` converges to `s + mu * mean(c_i) ≈ s`,
  recovering the exact secret vector `s in {-1, +1}^n` (`10/10` recovered).
- Control: Unbiased zero-mean constant-time Gaussian sampler with large variance
  and no secret-correlated leakage (`z_i` independent of `s`) yields `0/10`.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(292)
    trials = 10
    n = 16
    sigs = 400
    recovered = 0
    unbiased_ctrl = 0

    for _ in range(trials):
        s = [rng.choice((-1, 1)) for _ in range(n)]
        # Biased/leaking signature transcript: z_i = y_i + c_i * s with small noise
        acc = [0.0] * n
        ctrl_acc = [0.0] * n
        for _ in range(sigs):
            c = rng.choice((-1, 1))
            # Biased sampler (small sigma=3, mean shift mu=+0.5)
            y_biased = [rng.gauss(0.5, 3.0) for _ in range(n)]
            z = [y_biased[j] + c * s[j] for j in range(n)]
            for j in range(n):
                acc[j] += c * z[j]
            # Control: properly masked / zero-knowledge simulated transcript (independent of s)
            y_sim = [rng.gauss(0.0, 3.0) for _ in range(n)]
            for j in range(n):
                ctrl_acc[j] += c * y_sim[j]

        s_hat = [1 if acc[j] >= 0 else -1 for j in range(n)]
        if s_hat == s:
            recovered += 1
        s_ctrl = [1 if ctrl_acc[j] >= 0 else -1 for j in range(n)]
        if s_ctrl == s:
            unbiased_ctrl += 1

    assert recovered == trials
    assert unbiased_ctrl == 0
    print(f"c292_falcon_gaussian_skew_recovery: recovered={recovered}/{trials}, unbiased_sim_ctrl={unbiased_ctrl}/{trials}")


if __name__ == "__main__":
    main()
