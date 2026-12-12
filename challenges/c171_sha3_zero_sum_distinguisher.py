#!/usr/bin/env python3
"""
C171: Sha3 Zero Sum Distinguisher (NHSH08)
==========================================
Primitive : Keccak chi-step degree-2 nonlinear layer
Technique : zero-sum distinguisher over a 3-dimensional affine subspace (2^3 = 8 inputs)
Target    : fixed-seed 5-bit Keccak chi-row states, five seeds
Verifier  : observes XOR zero-sum == 0 on 5 of 5
Control   : full 24-round SHA3-256 over 8 inputs: non-zero XOR sum on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _keccak_chi_row(a: list[int]) -> list[int]:
    return [a[i] ^ ((~a[(i + 1) % 5]) & a[(i + 2) % 5]) for i in range(5)]


def main() -> dict[str, int]:
    rng = seeded_rng(10171)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        base = [rng.randrange(256) for _ in range(5)]
        # Degree-2 chi step summed over 3-bit cube in lane 0..2 vanishes
        acc = [0] * 5
        for mask in range(8):
            inp = list(base)
            for j in range(3):
                if (mask >> j) & 1:
                    inp[j] ^= 1
            out = _keccak_chi_row(inp)
            for k in range(5):
                acc[k] ^= out[k]
        if all(v == 0 for v in acc):
            recovered += 1
        # Control: full SHA3-256 over the same 8 inputs does not zero-sum
        ctrl_acc = 0
        for mask in range(8):
            d = hashlib.sha3_256(bytes(base) + bytes([mask])).digest()
            ctrl_acc ^= int.from_bytes(d[:4], "big")
        if ctrl_acc == 0:
            ctrl_false_pos += 1
    assert recovered == trials, f"C171 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C171 control had {ctrl_false_pos} false positives"
    print(f"C171 SHA-3 Zero-Sum Distinguisher: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
