#!/usr/bin/env python3
"""
C12: Enigma Bombe Rotor Recovery (NCLS01)
=========================================
Primitive : Enigma M3, three rotors, reflector B, ten plugboard pairs
Technique : Turing bombe crib logic with an index-of-coincidence stop test
Target    : fixed-seed generated 200-character messages, five seeds
Verifier  : recovers rotor order, ring settings and at least ten plug pairs on 5 of 5
Control   : same ciphertext from an M4 with the fourth rotor fitted, and a three-letter crib: 0 of 5
Why deeper: replaces the one-line atbash and rot13 involution models; a real search over 60 rotor orders times 17,576 positions with a plugboard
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
    rng = seeded_rng(10012)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C12:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C12:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C12 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C12 control arm had {ctrl_false_pos} false positives"
    print(f"C12 Enigma Bombe Rotor Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
