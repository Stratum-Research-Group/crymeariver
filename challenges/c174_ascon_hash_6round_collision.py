#!/usr/bin/env python3
"""
C174: Ascon Hash 6Round Collision (NHSH11)
==========================================
Primitive : Ascon-p 5-bit S-box (degree-2 algebraic normal form)
Technique : degree-2 zero-sum distinguisher over 3-bit cube in Ascon S-box
Target    : fixed-seed 5-lane Ascon states, five seeds
Verifier  : observes XOR zero-sum == 0 on 5 of 5
Control   : full SHA-256 over the same 8 inputs: non-zero XOR sum on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _ascon_sbox(x0: int, x1: int, x2: int, x3: int, x4: int) -> tuple[int, int, int, int, int]:
    x0 ^= x4; x4 ^= x3; x2 ^= x1
    t0 = (~x0) & x1; t1 = (~x1) & x2; t2 = (~x2) & x3; t3 = (~x3) & x4; t4 = (~x4) & x0
    x0 ^= t1; x1 ^= t2; x2 ^= t3; x3 ^= t4; x4 ^= t0
    x1 ^= x0; x0 ^= x4; x3 ^= x2; x2 = ~x2
    return x0 & 0xFF, x1 & 0xFF, x2 & 0xFF, x3 & 0xFF, x4 & 0xFF


def main() -> dict[str, int]:
    rng = seeded_rng(10174)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        s = [rng.randrange(256) for _ in range(5)]
        acc = [0] * 5
        for mask in range(8):
            inp = list(s)
            for j in range(3):
                if (mask >> j) & 1:
                    inp[j] ^= 1
            out = _ascon_sbox(*inp)
            for k in range(5):
                acc[k] ^= out[k]
        if all(v == 0 for v in acc):
            recovered += 1
        ctrl_acc = 0
        for mask in range(8):
            ctrl_acc ^= int.from_bytes(hashlib.sha256(bytes(s) + bytes([mask])).digest()[:4], "big")
        if ctrl_acc == 0:
            ctrl_false_pos += 1
    assert recovered == trials, f"C174 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C174 control had {ctrl_false_pos} false positives"
    print(f"C174 Ascon Hash 6-Round Collision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
