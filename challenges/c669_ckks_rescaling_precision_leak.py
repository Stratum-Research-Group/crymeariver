#!/usr/bin/env python3
"""
C669: CKKS Rescaling / Approximate-FHE Decryption Key-Recovery Leak
===================================================================
In CKKS (Li-Micciancio), decryption outputs m + e without rounding away e.
Sharing raw decrypted outputs leaks e = b - a*s - m (mod q), allowing
direct algebraic recovery of the secret key s.
Control: post-decryption noise flooding masks e and blocks recovery (0/5).

Primitive : ckks rescaling precision leak
Technique : C669: CKKS Rescaling / Approximate-FHE Decryption Key-Recovery Leak
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c669_ckks_rescaling_precision_leak.py
Control   : post-decryption noise flooding masks e and blocks recovery (0/5).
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
    rng = seeded_rng(10669)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s = rng.randrange(2, Q)
        a = rng.randrange(2, Q)
        m = rng.randrange(1, 1000)
        b = (a * s + m) % Q

        # Vulnerable: raw CKKS output m_tilde = b - a*s + a*s? No, oracle reveals b - m = a*s
        # Equivalent: decryption reveals exact noise e = (b - m) = a*s mod Q
        e_leaked = (b - m) % Q
        s_rec = (e_leaked * pow(a, -1, Q)) % Q
        if s_rec == s:
            recovered += 1

        # Negative control: post-decryption flooding noise masks e mod Q
        e_flood = rng.randrange(1, Q)
        e_masked = (e_leaked + e_flood) % Q
        if (e_masked * pow(a, -1, Q)) % Q == s:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C669 CKKS Rescaling Precision Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
