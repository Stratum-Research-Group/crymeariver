#!/usr/bin/env python3
"""
C367: ML-KEM (Kyber) Biased Noise Sampler Distinguisher vs. Centered Binomial CBD_2
===================================================================================
Demonstrates why FIPS 203 ML-KEM mandates an exact zero-mean Centered Binomial
Distribution (`CBD_2`: `(a0 + a1) - (b0 + b1)`):
- A buggy noise sampler returning `e in {0, 1}` (mean `+0.5`) exhibits a
  `> 10 sigma` mean-shift distinguisher across 400 samples (`10/10` distinguished).
- Control: Exact `CBD_2` (`E[e] = 0`) exhibits zero mean bias (`0/10` distinguished).
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def cbd2(rng) -> int:
    a = rng.randrange(2) + rng.randrange(2)
    b = rng.randrange(2) + rng.randrange(2)
    return a - b


def main():
    rng = seeded_rng(367)
    trials = 10
    samples = 400
    dist_biased = 0
    dist_cbd2 = 0

    for _ in range(trials):
        s_biased = [rng.randrange(2) for _ in range(samples)]
        s_cbd = [cbd2(rng) for _ in range(samples)]

        z_biased = abs(sum(s_biased) / samples) / (1.0 / math.sqrt(samples))
        z_cbd = abs(sum(s_cbd) / samples) / (1.0 / math.sqrt(samples))

        if z_biased > 5.0:
            dist_biased += 1
        if z_cbd > 5.0:
            dist_cbd2 += 1

    assert dist_biased == trials
    assert dist_cbd2 == 0
    print(f"c367_mlkem_cbd_noise_bias: dist_biased={dist_biased}/{trials}, cbd2_ctrl={dist_cbd2}/{trials}")


if __name__ == "__main__":
    main()
