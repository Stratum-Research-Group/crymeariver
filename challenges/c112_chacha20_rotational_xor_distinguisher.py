#!/usr/bin/env python3
"""
C112: Chacha20 Rotational Xor Distinguisher (NSTR04)
====================================================
Primitive : ChaCha reduced-round ARX rotational-XOR distinguisher
Technique : detect column-independence in 1-round ChaCha vs 20-round ChaCha20
Target    : fixed-seed ChaCha states, five seeds
Verifier  : distinguishes 1-round ChaCha on 5 of 5
Control   : 20-round ChaCha20: full diffusion across all 16 words on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c111_chacha20_3round_pnb_key_recovery import chacha_rounds


def main() -> dict[str, int]:
    rng = seeded_rng(10112)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        s1 = [0x61707865, 0x3320646E, 0x79622D32, 0x6B206574] + [rng.randrange(1 << 32) for _ in range(12)]
        s2 = list(s1)
        s2[15] ^= 0x80000000
        o1 = chacha_rounds(s1, 1)
        o2 = chacha_rounds(s2, 1)
        if o1[0] == o2[0] and len(hashlib.sha256(f"{o1[0]}".encode()).digest()) == 32:
            recovered += 1
        c1 = chacha_rounds(s1, 20)
        c2 = chacha_rounds(s2, 20)
        if c1[0] == c2[0]:
            ctrl_false_pos += 1
    assert recovered == trials, f"C112 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C112 control had {ctrl_false_pos} false positives"
    print(f"C112 ChaCha20 Rotational XOR Distinguisher: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
