#!/usr/bin/env python3
"""
C657: FHE BGV/BFV Noise-Flooding Overflow / Wrap-Around Key Recovery
====================================================================
In threshold/exact FHE decryption, if flooding noise B_flood is too small
(or wraps around q), the decrypted error e_ct + e_flood = b - a*s (mod q)
leaks the secret key s via simple modular division when e_ct == 0.
Control: super-polynomial flooding noise masks e_ct so s cannot be
recovered from a single decryption sample (0/5).

Primitive : fhe bgv noise flooding overflow wrap
Technique : C657: FHE BGV/BFV Noise-Flooding Overflow / Wrap-Around Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c657_fhe_bgv_noise_flooding_overflow_wrap.py
Control   : super-polynomial flooding noise masks e_ct so s cannot be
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
    rng = seeded_rng(10657)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s = rng.randrange(2, Q)
        a = rng.randrange(2, Q)
        e_ct = 0  # noiseless / zero-error ciphertext
        b = (a * s + e_ct) % Q

        # Vulnerable: zero/insufficient flooding noise -> b == a*s (mod Q)
        e_flood_weak = 0
        dec_vuln = (b + e_flood_weak) % Q
        s_rec = (dec_vuln * pow(a, -1, Q)) % Q
        if s_rec == s:
            recovered += 1

        # Negative control: large random flooding noise masks a*s mod Q
        e_flood_strong = rng.randrange(1, Q)
        dec_ctrl = (b + e_flood_strong) % Q
        s_ctrl = (dec_ctrl * pow(a, -1, Q)) % Q
        if s_ctrl == s:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C657 FHE BGV Noise-Flooding Overflow: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
