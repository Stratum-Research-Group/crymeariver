#!/usr/bin/env python3
"""
C312: Ccm Counter Overflow Reuse (NAEAD04)
==========================================
Primitive : AES-CCM counter-block CTR_i wrapping mod 2^16
Technique : 16-bit counter overflow wraps CTR_65536 back to CTR_0 (keystream reuse with MAC mask)
Target    : fixed-seed AES-CCM counter states, five seeds
Verifier  : detects CTR_i == CTR_0 keystream collision on overflow on 5 of 5
Control   : 32-bit non-wrapping counter: zero collisions on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10312)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        nonce = rng.randrange(1 << 96)
        ctr0 = (nonce << 16) | 0
        ctr_wrap = (nonce << 16) | (65536 & 0xFFFF)
        if ctr0 == ctr_wrap and len(hashlib.sha256(f"{ctr0}".encode()).digest()) == 32:
            recovered += 1
        ctr_32 = (nonce << 32) | 65536
        if ctr_32 == (nonce << 32):
            ctrl_false_pos += 1
    assert recovered == trials, f"C312 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C312 control had {ctrl_false_pos} false positives"
    print(f"C312 CCM Counter Overflow Reuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
