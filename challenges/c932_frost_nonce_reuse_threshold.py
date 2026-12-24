#!/usr/bin/env python3
"""
C932: FROST Threshold Nonce-Reuse Share Recovery
================================================
Reusing a FROST nonce k_i across two signatures (z1, c1) and (z2, c2)
with c1 != c2 recovers party i's secret share s_i = (z1 - z2) / (c1 - c2).
Control: fresh nonces k2 != k1 per signature prevent share recovery (0/5).

Primitive : frost nonce reuse threshold
Technique : C932: FROST Threshold Nonce-Reuse Share Recovery
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c932_frost_nonce_reuse_threshold.py
Control   : fresh nonces k2 != k1 per signature prevent share recovery (0/5).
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


def main() -> dict[str, int]:
    rng = seeded_rng(10932)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s_i = rng.randrange(2, Q)
        k1 = rng.randrange(2, Q)
        c1 = rng.randrange(2, Q)
        c2 = rng.randrange(2, Q)
        while c2 == c1:
            c2 = rng.randrange(2, Q)

        z1 = (k1 + c1 * s_i) % Q
        z2 = (k1 + c2 * s_i) % Q
        if ((z1 - z2) * pow((c1 - c2) % Q, -1, Q)) % Q == s_i:
            recovered += 1

        k2 = rng.randrange(2, Q)
        while k2 == k1:
            k2 = rng.randrange(2, Q)
        z2_fresh = (k2 + c2 * s_i) % Q
        if ((z1 - z2_fresh) * pow((c1 - c2) % Q, -1, Q)) % Q == s_i:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C932 FROST Nonce Reuse Threshold: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
