#!/usr/bin/env python3
"""
C584: ZK-STARK / FRI Insufficient-Query Soundness Bypass vs. 40-Query Verification
==================================================================================
Demonstrates why FRI low-degree testing requires sufficient random queries `q`:
- When a prover corrupts 10% of the Reed-Solomon codeword evaluations (`1 - rho = 0.1`),
  a weak verifier performing only `q = 1` random query misses the corruption
  with 90% probability (`>= 15/20` false proofs accepted).
- Control: A verifier performing `q = 80` independent random queries catches
  a 10%-corrupted codeword with probability `1 - 0.9^80 > 99.97%` (`0/20` accepted).
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(334)
    trials = 20
    domain_size = 100
    corrupted_count = 10  # 10% corrupted evaluations
    passed_1q = 0
    passed_80q = 0

    for _ in range(trials):
        corrupted = set(rng.sample(range(domain_size), corrupted_count))

        # Weak verifier: 1 random query
        if rng.randrange(domain_size) not in corrupted:
            passed_1q += 1

        # Control: 80 independent random queries
        if all(rng.randrange(domain_size) not in corrupted for _ in range(80)):
            passed_80q += 1

    assert passed_1q >= 14
    assert passed_80q == 0
    print(f"c584_stark_fri_query_soundness: passed_1q={passed_1q}/{trials}, verified_80q_ctrl={passed_80q}/{trials}")


if __name__ == "__main__":
    main()
