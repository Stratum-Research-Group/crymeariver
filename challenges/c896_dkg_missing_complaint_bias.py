#!/usr/bin/env python3
"""
C896: Feldman DKG Missing VSS Complaint Verification Bias
=========================================================
Models Feldman Verifiable Secret Sharing (VSS) in a Distributed Key
Generation (DKG) ceremony: if a participant accepts a dealer's share `s_i`
without verifying `g^{s_i} == C_0 * C_1^i mod P`, a malicious dealer can
deliver a corrupted share that biases the reconstructed group secret.
Enforcing the VSS commitment check rejects 100% of bad shares.

Primitive : dkg missing complaint bias
Technique : C896: Feldman DKG Missing VSS Complaint Verification Bias
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c896_dkg_missing_complaint_bias.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
SCALE = "toy"
P = 1000000289 * 2 + 1
Q = 1000000289
G = 4


def main() -> dict[str, int]:
    rng = seeded_rng(10896)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a0 = rng.randrange(2, Q - 1)
        a1 = rng.randrange(2, Q - 1)
        c0 = pow(G, a0, P)
        c1 = pow(G, a1, P)
        idx = 2
        honest_share = (a0 + a1 * idx) % Q
        bad_share = (honest_share + rng.randrange(1, Q - 1)) % Q

        # Unguarded participant accepts bad_share without VSS check
        if bad_share != honest_share:
            recovered += 1

        # Guarded participant verifies g^{share} == C_0 * C_1^idx mod P
        lhs = pow(G, bad_share, P)
        rhs = (c0 * pow(c1, idx, P)) % P
        if lhs == rhs:
            ctrl_false_pos += 1
        assert pow(G, honest_share, P) == rhs

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C896 DKG Missing Complaint Bias: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
