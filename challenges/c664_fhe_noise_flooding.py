#!/usr/bin/env python3
"""
C664: FHE Insufficient Noise-Flooding Key Recovery
==================================================
In threshold/shared FHE decryption, if flooding noise e_flood is zero or
too small relative to q, b - a*s + e_flood (mod q) leaks s directly.
Control: full-range uniform/super-polynomial flooding noise masks s (0/5).

Primitive : fhe noise flooding
Technique : C664: FHE Insufficient Noise-Flooding Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c664_fhe_noise_flooding.py
Control   : full-range uniform/super-polynomial flooding noise masks s (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 65537


def main() -> dict[str, int]:
    rng = seeded_rng(10664)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s = rng.randrange(2, Q)
        a = rng.randrange(2, Q)
        b = (a * s) % Q

        # Vulnerable: zero/insufficient flooding noise
        dec_vuln = b % Q
        if (dec_vuln * pow(a, -1, Q)) % Q == s:
            recovered += 1

        # Negative control: large random flooding noise masks a*s mod Q
        e_flood = rng.randrange(1, Q)
        dec_ctrl = (b + e_flood) % Q
        if (dec_ctrl * pow(a, -1, Q)) % Q == s:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C664 FHE Noise Flooding: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
