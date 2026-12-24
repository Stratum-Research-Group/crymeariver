#!/usr/bin/env python3
"""
C875: Sigma-Protocol Commitment-R Reuse Witness Extraction
==========================================================
Reusing commitment R = g^k across two Sigma-protocol transcripts
(R, c1, z1) and (R, c2, z2) with c1 != c2 recovers the secret witness
sk = (z1 - z2) / (c1 - c2) (mod q).
Control: fresh k per transcript prevents witness extraction (0/5).

Primitive : sigma protocol challenge reuse
Technique : C875: Sigma-Protocol Commitment-R Reuse Witness Extraction
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c875_sigma_protocol_challenge_reuse.py
Control   : fresh k per transcript prevents witness extraction (0/5).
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
    rng = seeded_rng(10875)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk = rng.randrange(2, Q)
        k1 = rng.randrange(2, Q)
        c1 = rng.randrange(2, Q)
        c2 = rng.randrange(2, Q)
        while c2 == c1:
            c2 = rng.randrange(2, Q)

        z1 = (k1 + c1 * sk) % Q
        z2 = (k1 + c2 * sk) % Q
        sk_rec = ((z1 - z2) * pow((c1 - c2) % Q, -1, Q)) % Q
        if sk_rec == sk:
            recovered += 1

        k2 = rng.randrange(2, Q)
        while k2 == k1:
            k2 = rng.randrange(2, Q)
        z2_fresh = (k2 + c2 * sk) % Q
        sk_ctrl = ((z1 - z2_fresh) * pow((c1 - c2) % Q, -1, Q)) % Q
        if sk_ctrl == sk:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C875 Sigma Protocol Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
