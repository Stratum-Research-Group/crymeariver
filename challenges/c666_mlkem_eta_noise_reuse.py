#!/usr/bin/env python3
"""
C666: ML-KEM Ephemeral Eta-Noise / Randomness Reuse Attack
==========================================================
If two ML-KEM encapsulations reuse the same ephemeral randomness r
(and CBD noise e_1, e_2), then v_1 - v_2 cancels s^T u = t^T r + e_2,
leaking the plaintext difference m_1 - m_2 (mod q).
Control: fresh CSPRNG r per encapsulation prevents cancellation (0/5).

Primitive : mlkem eta noise reuse
Technique : C666: ML-KEM Ephemeral Eta-Noise / Randomness Reuse Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c666_mlkem_eta_noise_reuse.py
Control   : fresh CSPRNG r per encapsulation prevents cancellation (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 3329


def main() -> dict[str, int]:
    rng = seeded_rng(10666)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        t = rng.randrange(1, Q)
        m1 = rng.randrange(1, Q)
        m2 = rng.randrange(1, Q)
        while m2 == m1:
            m2 = rng.randrange(1, Q)
        delta_m = (m1 - m2) % Q

        # Vulnerable: reused r and e2
        r_shared = rng.randrange(1, Q)
        e2_shared = rng.randrange(0, 3)
        v1 = (t * r_shared + e2_shared + m1) % Q
        v2 = (t * r_shared + e2_shared + m2) % Q
        if (v1 - v2) % Q == delta_m:
            recovered += 1

        # Negative control: fresh r1 != r2 per encapsulation
        r1 = rng.randrange(1, Q)
        r2 = rng.randrange(1, Q)
        while r2 == r1:
            r2 = rng.randrange(1, Q)
        v1_fresh = (t * r1 + e2_shared + m1) % Q
        v2_fresh = (t * r2 + e2_shared + m2) % Q
        if (v1_fresh - v2_fresh) % Q == delta_m:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C666 ML-KEM Eta Noise Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
