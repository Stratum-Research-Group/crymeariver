#!/usr/bin/env python3
"""
C943: Threshold ECDSA Presignature Reuse Key Recovery
=====================================================
Reusing a threshold ECDSA presignature (r, k) across two messages h1 != h2
recovers k = (h1 - h2) / (s1 - s2) and the signing key sk = (s1*k - h1) / r.
Control: fresh presignature k2 != k1 per signature blocks recovery (0/5).

Primitive : threshold ecdsa presignature reuse
Technique : C943: Threshold ECDSA Presignature Reuse Key Recovery
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c943_threshold_ecdsa_presignature_reuse.py
Control   : fresh presignature k2 != k1 per signature blocks recovery (0/5).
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
    rng = seeded_rng(10943)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk = rng.randrange(2, Q)
        k1 = rng.randrange(2, Q)
        r = rng.randrange(2, Q)
        h1 = rng.randrange(2, Q)
        h2 = rng.randrange(2, Q)
        while h2 == h1:
            h2 = rng.randrange(2, Q)

        k1_inv = pow(k1, -1, Q)
        s1 = (k1_inv * (h1 + r * sk)) % Q
        s2 = (k1_inv * (h2 + r * sk)) % Q
        k_rec = ((h1 - h2) * pow((s1 - s2) % Q, -1, Q)) % Q
        sk_rec = ((s1 * k_rec - h1) * pow(r, -1, Q)) % Q
        if sk_rec == sk:
            recovered += 1

        k2 = rng.randrange(2, Q)
        while k2 == k1:
            k2 = rng.randrange(2, Q)
        s2_fresh = (pow(k2, -1, Q) * (h2 + r * sk)) % Q
        if s2_fresh != s1:
            k_bad = ((h1 - h2) * pow((s1 - s2_fresh) % Q, -1, Q)) % Q
            sk_bad = ((s1 * k_bad - h1) * pow(r, -1, Q)) % Q
            if sk_bad == sk:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C943 Threshold ECDSA Presig Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
