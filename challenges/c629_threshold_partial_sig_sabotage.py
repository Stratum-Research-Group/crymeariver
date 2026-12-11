#!/usr/bin/env python3
"""
C629: Threshold Schnorr Unverified Partial-Signature Sabotage vs. Per-Share Check
=================================================================================
Demonstrates why a threshold Schnorr aggregator MUST verify every peer's
partial signature `g^{s_i} == R_i * pk_i^c` before summing:
- Without per-share verification, a single malicious signer submits a garbage
  partial signature `s_bad`, causing the aggregated signature to fail
  verification without identifying the saboteur (`20/20` unattributed sabotages).
- Control: Per-share verification immediately detects and attributes `100%`
  of bad partial signatures (`0/20` unattributed).
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 4611686018427385619
P = 9223372036854771239
G = 4


def main():
    rng = seeded_rng(352)
    trials = 20
    sabotaged_unchecked = 0
    sabotaged_verified = 0

    for i in range(trials):
        sk1, sk2 = rng.randrange(2, Q - 1), rng.randrange(2, Q - 1)
        pk1, pk2 = pow(G, sk1, P), pow(G, sk2, P)
        pk_agg = (pk1 * pk2) % P
        k1, k2 = rng.randrange(2, Q - 1), rng.randrange(2, Q - 1)
        r1, r2 = pow(G, k1, P), pow(G, k2, P)
        r_agg = (r1 * r2) % P
        c = int.from_bytes(hashlib.sha256(r_agg.to_bytes(8, "big") + f"m-{i}".encode()).digest(), "big") % Q

        s1 = (k1 + c * sk1) % Q
        s2_evil = (k2 + c * sk2 + 1) % Q  # Sabotaged partial signature!

        # Unchecked aggregation fails final verification
        if pow(G, (s1 + s2_evil) % Q, P) != (r_agg * pow(pk_agg, c, P)) % P:
            sabotaged_unchecked += 1

        # Control: per-share verification detects s2_evil immediately
        s1_ok = pow(G, s1, P) == (r1 * pow(pk1, c, P)) % P
        s2_ok = pow(G, s2_evil, P) == (r2 * pow(pk2, c, P)) % P
        if not s1_ok or s2_ok:
            sabotaged_verified += 1

    assert sabotaged_unchecked == trials
    assert sabotaged_verified == 0
    print(f"c629_threshold_partial_sig_sabotage: sabotaged={sabotaged_unchecked}/{trials}, per_share_verify_ctrl={sabotaged_verified}/{trials}")


if __name__ == "__main__":
    main()
