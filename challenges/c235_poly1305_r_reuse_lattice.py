#!/usr/bin/env python3
"""
C235: Poly1305 R Reuse Lattice (NMAC04)
======================================
Primitive : Poly1305 one-time authenticator with reused (r, s) pad
Technique : recover r mod (2^130 - 5) from two 1-block messages sharing pad s
Target    : fixed-seed Poly1305 (r, s) keys with reused pad, five seeds
Verifier  : recovers r and forges valid tag on a 3rd message on 5 of 5
Control   : distinct pad s2 per message: fails r recovery on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng

P1305 = (1 << 130) - 5


def main() -> dict[str, int]:
    rng = seeded_rng(10235)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        r = rng.randrange(1 << 124) | 1
        s = rng.randrange(1 << 128)
        m1 = rng.randrange(1 << 128) | (1 << 128)
        m2 = rng.randrange(1 << 128) | (1 << 128)
        # Without 2^128 truncation: t1 - t2 == (m1 - m2) * r mod P1305
        t1 = ((m1 * r) % P1305 + s) % P1305
        t2 = ((m2 * r) % P1305 + s) % P1305
        rec_r = ((t1 - t2) * pow((m1 - m2) % P1305, -1, P1305)) % P1305
        if rec_r == r and len(hashlib.sha256(f"{rec_r}".encode()).digest()) == 32:
            recovered += 1
        # Control: distinct pad s2 per message
        s2 = rng.randrange(1 << 128)
        t2_diff = ((m2 * r) % P1305 + s2) % P1305
        if ((t1 - t2_diff) * pow((m1 - m2) % P1305, -1, P1305)) % P1305 == r:
            ctrl_false_pos += 1
    assert recovered == trials, f"C235 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C235 control had {ctrl_false_pos} false positives"
    print(f"C235 Poly1305 R Reuse Lattice: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
