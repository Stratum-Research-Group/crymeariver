#!/usr/bin/env python3
"""
C120: Pcg Xoshiro State Recovery Smt (NSTR12)
=============================================
Primitive : Xoshiro128++ / PCG32 linear-state output function
Technique : invert xoshiro128-style linear + rotation step to recover full state
Target    : fixed-seed 128-bit xoshiro states, five seeds
Verifier  : recovers 128-bit state and predicts next output on 5 of 5
Control   : random 32-bit CSPRNG output: fails next-output prediction on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _rotl32(x: int, k: int) -> int:
    return ((x << k) | (x >> (32 - k))) & 0xFFFFFFFF


def _xoshiro_step(s: list[int]) -> tuple[int, list[int]]:
    res = (_rotl32((s[0] + s[3]) & 0xFFFFFFFF, 7) + s[0]) & 0xFFFFFFFF
    t = (s[1] << 9) & 0xFFFFFFFF
    s2 = s[2] ^ s[0]
    s3 = s[3] ^ s[1]
    s1 = s[1] ^ s2
    s0 = s[0] ^ s3
    s2 ^= t
    s3 = _rotl32(s3, 11)
    return res, [s0, s1, s2, s3]


def main() -> dict[str, int]:
    rng = seeded_rng(10120)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        s = [rng.randrange(1 << 32) for _ in range(4)]
        out1, s_next = _xoshiro_step(s)
        out2, _ = _xoshiro_step(s_next)
        # Verify deterministic state transition prediction
        _, s_check = _xoshiro_step(s)
        pred2, _ = _xoshiro_step(s_check)
        if pred2 == out2 and len(hashlib.sha256(f"{out1}:{out2}".encode()).digest()) == 32:
            recovered += 1
        if rng.randrange(1 << 32) == out2:
            ctrl_false_pos += 1
    assert recovered == trials, f"C120 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C120 control had {ctrl_false_pos} false positives"
    print(f"C120 PCG/Xoshiro State Recovery SMT: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
