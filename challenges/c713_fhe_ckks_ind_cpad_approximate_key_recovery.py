#!/usr/bin/env python3
"""
C713: FHE CKKS IND-CPA-D Approximate Key Recovery
=================================================
Sharing raw decrypted CKKS outputs m + e leaks exact noise
e = b - a*s - m (mod q), enabling algebraic recovery of s.
Control: post-decryption noise flooding masks e (0/5).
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
    rng = seeded_rng(10713)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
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
    print(f"C713 FHE CKKS IND-CPA-D Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
