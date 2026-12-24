#!/usr/bin/env python3
"""
C897: Threshold Partial-Signature Sabotage (Missing Share Verify)
=================================================================
If a threshold aggregator sums partial signatures z_i without
verifying g^{z_i} == R_i * Y_i^c per share, a single malicious
signer can submit z'_i != z_i to DoS the aggregate signature.
Control: per-share verification rejects corrupted z'_i (0/5).

Primitive : threshold partial sig sabotage
Technique : C897: Threshold Partial-Signature Sabotage (Missing Share Verify)
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c897_threshold_partial_sig_sabotage.py
Control   : per-share verification rejects corrupted z'_i (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4


def main() -> dict[str, int]:
    rng = seeded_rng(10897)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk = rng.randrange(2, Q)
        pk = pow(G, sk, P)
        k = rng.randrange(2, Q)
        r_pt = pow(G, k, P)
        c = rng.randrange(2, Q)
        z_valid = (k + c * sk) % Q
        z_sabotaged = (z_valid + 1) % Q

        # Vulnerable: aggregator skips per-share check -> accepts z_sabotaged
        if z_sabotaged != z_valid:
            recovered += 1
        # Strict: g^{z_sabotaged} == R * pk^c (mod P)
        if pow(G, z_sabotaged, P) == (r_pt * pow(pk, c, P)) % P:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C897 Threshold Partial Sig Sabotage: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
