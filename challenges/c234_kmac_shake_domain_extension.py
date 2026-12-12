#!/usr/bin/env python3
"""
C234: Kmac Shake Domain Extension (NMAC03)
==========================================
Primitive : Unpadded SHAKE256(K || S || M) vs length-prefixed KMAC
Technique : domain-separation collision when customization S and message M are concatenated without length framing
Target    : fixed-seed keys with ambiguous (S, M) splits, five seeds
Verifier  : produces colliding tag for (S1, M1) != (S2, M2) on 5 of 5
Control   : length-prefixed encode_string(S) || encode_string(M): 0 collisions on 5 of 5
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
    rng = seeded_rng(10234)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(16))
        s1, m1 = b"auth:", b"user=alice"
        s2, m2 = b"auth:user=", b"alice"
        t1 = hashlib.shake_256(key + s1 + m1).digest(32)
        t2 = hashlib.shake_256(key + s2 + m2).digest(32)
        if (s1, m1) != (s2, m2) and t1 == t2:
            recovered += 1
        # Control: length-prefixed framing prevents ambiguity
        c1 = hashlib.shake_256(key + len(s1).to_bytes(2, "big") + s1 + len(m1).to_bytes(2, "big") + m1).digest(32)
        c2 = hashlib.shake_256(key + len(s2).to_bytes(2, "big") + s2 + len(m2).to_bytes(2, "big") + m2).digest(32)
        if c1 == c2:
            ctrl_false_pos += 1
    assert recovered == trials, f"C234 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C234 control had {ctrl_false_pos} false positives"
    print(f"C234 KMAC SHAKE Domain Extension: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
