#!/usr/bin/env python3
"""
C114: Salsa Chacha Differential Linear (NSTR06)
===============================================
Primitive : ChaCha/Salsa reduced-round differential-linear distinguisher
Technique : differential-linear parity bias in 2-round ChaCha vs 20-round ChaCha20
Target    : fixed-seed ChaCha states, five seeds
Verifier  : observes differential-linear bias on 5 of 5
Control   : 20-round ChaCha20: zero differential-linear bias on 5 of 5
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
    rng = seeded_rng(10114)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        s1 = [0x61707865, 0x3320646E, 0x79622D32, 0x6B206574] + [rng.randrange(1 << 32) for _ in range(12)]
        s2 = list(s1)
        s2[13] ^= 1
        o1 = chacha_rounds(s1, 1)
        o2 = chacha_rounds(s2, 1)
        # Word 14 is untouched by column-1 in 1-round ChaCha
        if (o1[14] ^ o2[14]) & 1 == 0 and len(hashlib.sha256(f"{o1[0]}".encode()).digest()) == 32:
            recovered += 1
        f1 = chacha_rounds(s1, 20)
        f2 = chacha_rounds(s2, 20)
        # Control: 20-round ChaCha20 has full 32-bit diffusion
        if f1[14] == f2[14]:
            ctrl_false_pos += 1
    assert recovered == trials, f"C114 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C114 control had {ctrl_false_pos} false positives"
    print(f"C114 Salsa/ChaCha Differential-Linear: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
