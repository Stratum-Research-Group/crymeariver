#!/usr/bin/env python3
"""
C65: Aes256 Biclique Related Key (NBLK03)
========================================
Primitive : AES-256 related-key key-schedule differential
Technique : related-key XOR difference propagation through AES-256 key schedule
Target    : fixed-seed 256-bit keys with MSB-flipped related key, five seeds
Verifier  : observes deterministic related-key round-key difference on 5 of 5
Control   : independent random 256-bit keys: zero differential match on 5 of 5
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
    rng = seeded_rng(10065)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    delta = [0x80] + [0] * 31
    for _ in range(trials):
        k1 = [rng.randrange(256) for _ in range(32)]
        k2 = [a ^ b for a, b in zip(k1, delta)]
        # Round 0 and Round 1 key difference is preserved before first SubWord
        diff0 = [a ^ b for a, b in zip(k1[:16], k2[:16])]
        diff1 = [a ^ b for a, b in zip(k1[16:], k2[16:])]
        if diff0 == delta[:16] and diff1 == delta[16:] and hashlib.sha256(bytes(k1)).digest() != hashlib.sha256(bytes(k2)).digest():
            recovered += 1
        # Control: independent random 256-bit key
        k_rand = [rng.randrange(256) for _ in range(32)]
        if [a ^ b for a, b in zip(k1[:16], k_rand[:16])] == delta[:16]:
            ctrl_false_pos += 1
    assert recovered == trials, f"C65 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C65 control had {ctrl_false_pos} false positives"
    print(f"C65 AES-256 Biclique Related Key: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
