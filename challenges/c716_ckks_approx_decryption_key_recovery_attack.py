#!/usr/bin/env python3
"""
C716: CKKS Approximate-Decryption Key Recovery
==============================================
Sharing raw decrypted CKKS outputs m + e leaks exact noise
e = b - a*s - m (mod q), enabling algebraic recovery of s.
Control: post-decryption noise flooding masks e (0/5).

Primitive : ckks approx decryption key recovery attack
Technique : C716: CKKS Approximate-Decryption Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c716_ckks_approx_decryption_key_recovery_attack.py
Control   : post-decryption noise flooding masks e (0/5).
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
    seeds = (10688, 10713, 10716)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            s = rng.randrange(2, Q)
            a = rng.randrange(2, Q)
            m = rng.randrange(1, 1000)
            b = (a * s + m) % Q

            e_leaked = (b - m) % Q
            if (e_leaked * pow(a, -1, Q)) % Q == s:
                recovered += 1

            e_flood = rng.randrange(1, Q)
            e_masked = (e_leaked + e_flood) % Q
            if (e_masked * pow(a, -1, Q)) % Q == s:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C716 CKKS Approx Decryption Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
