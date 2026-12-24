#!/usr/bin/env python3
"""
C531: Threshold ECDSA (GG18 / BitForge-Style) Missing Paillier MtA Range Proof
==============================================================================
Vulnerable behavior:
  In GG18 / Lindell threshold ECDSA, Multiplicative-to-Additive (MtA)
  share conversion computes `alpha + beta = a * b mod q` by homomorphically
  evaluating `Enc(a * b + beta')` under Party A's Paillier key `N`.
  Soundness requires a zero-knowledge range proof that `|a| < q^3` (with
  `N > q^8`) so `a * b` never wraps modulo `N`. If Party B omits the
  range proof, a malicious Party A can submit `a_mal = floor(N / k)` so
  that `a_mal * b` wraps modulo `N` iff `b >= k`, creating a binary
  oracle that recovers Party B's secret share `b` via binary search!

Fix:
  Verify the ZK range proof `0 <= a < q^3` (and `N > q^8`) before
  performing the homomorphic MtA multiplication; reject any out-of-range
  ciphertext.

Primitive : threshold ecdsa gg18 missing paillier range proof
Technique : C531: Threshold ECDSA (GG18 / BitForge-Style) Missing Paillier MtA Range Proof
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c531_threshold_ecdsa_gg18_missing_paillier_range_proof.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def mta_oracle_vulnerable(a_mal: int, b_secret: int, N: int) -> bool:
    """Returns True iff a_mal * b_secret wrapped modulo N (observable via signature failure)."""
    return (a_mal * b_secret) >= N


def mta_verify_range_proof(a: int, q: int, N: int) -> bool:
    """Enforces GG18 MtA range check: N > q^8 and 0 <= a < q^3."""
    return N > (q ** 8) and (0 <= a < (q ** 3))


def main():
    rng = seeded_rng(410)
    q = 65521  # 16-bit prime curve order for fast, exact demonstration
    N = (q ** 8) + 1000003  # Valid Paillier modulus > q^8
    b_secret = rng.randrange(1, q)

    # Attack: binary search for b_secret using out-of-range a_mal = ceil(N / mid)
    lo, hi = 1, q - 1
    queries = 0
    while lo < hi:
        mid = (lo + hi + 1) // 2
        a_mal = (N + mid - 1) // mid  # smallest integer with a_mal * mid >= N
        queries += 1
        if mta_oracle_vulnerable(a_mal, b_secret, N):
            lo = mid
        else:
            hi = mid - 1

    assert lo == b_secret, f"Expected b={b_secret}, recovered {lo}"

    # Fix: every binary-search probe a_mal violates the range proof |a| < q^3
    sample_probe = (N + (q // 2) - 1) // (q // 2)
    assert not mta_verify_range_proof(sample_probe, q, N)
    assert mta_verify_range_proof(rng.randrange(1, q), q, N)

    print(f"c531_threshold_ecdsa_gg18_missing_paillier_range_proof: recovered b={lo} in {queries} wraparound probes, ZK range-proof fix rejects PASS")
    return {"recovered_b": lo, "queries": queries}


if __name__ == "__main__":
    main()
