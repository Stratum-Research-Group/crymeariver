#!/usr/bin/env python3
"""
C844: HyperNova Folding Missing Slack/Cross-Term Commitment
===========================================================
Deriving folding challenge r = H(U_1, U_2) before committing to
cross-term T lets a prover choose T adaptively to cancel R1CS errors.
Control: binding T into r = H(U_1, U_2, T) prevents cancellation (0/5).

Primitive : zk hypernova folding missing slack error term
Technique : C844: HyperNova Folding Missing Slack/Cross-Term Commitment
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c844_zk_hypernova_folding_missing_slack_error_term.py
Control   : binding T into r = H(U_1, U_2, T) prevents cancellation (0/5).
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def h_challenge(data: bytes) -> int:
    return (int.from_bytes(hashlib.sha256(data).digest(), "big") % (Q - 1)) + 1


def main() -> dict[str, int]:
    seeds = (10839, 10844, 10871)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            u1 = rng.randbytes(16)
            u2 = rng.randbytes(16)
            err1 = rng.randrange(1, Q)
            err2 = rng.randrange(1, Q)

            r_vuln = h_challenge(u1 + u2)
            t_adaptive = (-(err1 + (r_vuln * r_vuln % Q) * err2) * pow(r_vuln, -1, Q)) % Q
            if (err1 + r_vuln * t_adaptive + (r_vuln * r_vuln % Q) * err2) % Q == 0:
                recovered += 1

            r_strict = h_challenge(u1 + u2 + t_adaptive.to_bytes(8, "big"))
            if (err1 + r_strict * t_adaptive + (r_strict * r_strict % Q) * err2) % Q == 0:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C844 HyperNova Missing Slack Term: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
