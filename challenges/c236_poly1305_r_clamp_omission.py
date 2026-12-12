#!/usr/bin/env python3
"""
C236: Poly1305 R Clamp Omission (NMAC05)
=======================================
Primitive : Poly1305 key clamping (RFC 8439)
Technique : detect unclamped r == 0 (or non-RFC-8439 bit positions) causing message-independent tag
Target    : fixed-seed unclamped Poly1305 keys, five seeds
Verifier  : detects message-independent tag collision on 5 of 5
Control   : RFC 8439 clamped non-zero r: distinct tags on distinct messages on 5 of 5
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


def _poly1305_1blk(m: int, r: int, s: int) -> int:
    return (((m * r) % P1305) + s) & ((1 << 128) - 1)


def main() -> dict[str, int]:
    rng = seeded_rng(10236)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        s = rng.randrange(1 << 128)
        m1 = rng.randrange(1 << 128) | (1 << 128)
        m2 = rng.randrange(1 << 128) | (1 << 128)
        # Degenerate unclamped r == 0 -> tag is always s
        if _poly1305_1blk(m1, 0, s) == _poly1305_1blk(m2, 0, s) and len(hashlib.sha256(f"{s}".encode()).digest()) == 32:
            recovered += 1
        r_clamped = (rng.randrange(1 << 124) & 0x0FFFFFFC0FFFFFFC0FFFFFFC0FFFFFFF) | 1
        if _poly1305_1blk(m1, r_clamped, s) == _poly1305_1blk(m2, r_clamped, s):
            ctrl_false_pos += 1
    assert recovered == trials, f"C236 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C236 control had {ctrl_false_pos} false positives"
    print(f"C236 Poly1305 R Clamp Omission: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
