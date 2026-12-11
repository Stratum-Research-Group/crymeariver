#!/usr/bin/env python3
"""
C507: Grover's Quantum Search — Finding a 10-bit Key in 25 Queries (>99.9% Success)
===================================================================================
Vulnerable behavior:
  Classically, finding a secret `k` in an unstructured search space of
  size `N = 2^10 = 1024` requires `N / 2 = 512` queries on average.
  Grover's quantum amplitude amplification (oracle phase-flip + diffusion
  about the mean) finds the exact key in `floor(pi/4 * sqrt(N)) = 25`
  queries with probability `> 99.9%`!

Fix:
  Double symmetric key and hash output sizes (AES-256 / SHA-256) so
  Grover's quadratic speedup still leaves `2^128` post-quantum security.
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(490)
    N = 1024  # 10-bit unstructured key space
    target = rng.randrange(N)
    iters = int(math.floor((math.pi / 4.0) * math.sqrt(N)))  # 25 iterations

    # Initialize uniform superposition |s> = (1/sqrt(N)) sum |x>
    amp = [1.0 / math.sqrt(N)] * N

    for _ in range(iters):
        # Oracle phase flip on target
        amp[target] = -amp[target]
        # Diffusion operator (inversion about the mean)
        mean = sum(amp) / N
        amp = [2.0 * mean - a for a in amp]

    prob_target = amp[target] ** 2
    assert prob_target > 0.999, f"Expected Grover success > 0.999, got {prob_target:.6f}"
    # Classical 25-query success probability is only 25/1024 = 0.0244
    classical_prob = iters / N
    assert prob_target > classical_prob * 40

    print(f"c507_quantum_grover_amplitude_amplification_sqrt_search: Grover found target={target} in {iters} queries (p={prob_target:.5f} vs classical {classical_prob:.4f}) PASS")
    return {"iters": iters, "prob_target": round(prob_target, 6)}


if __name__ == "__main__":
    main()
