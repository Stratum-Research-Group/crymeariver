#!/usr/bin/env python3
"""
C31: Reduced-Round (1-Round) Speck32/64 Differential Distinguisher
===================================================================
Demonstrates a probability-1 MSB differential characteristic on 1-round
Speck32/64: input difference `(dx = 0x0080, dy = 0x0000)` rotates right by 7
to `0x0001`? Even cleaner: `(dx = 0x0040, dy = 0x0000)` -> `ROR7(0x0040) = 0x8000`,
which flips only the MSB of the modular addition with probability 1 (no carry
out of bit 15), producing exact output difference `(0x8000, 0x8000)`:
- Attack: `20/20` 1-round Speck32/64 pairs match `(0x8000, 0x8000)`.
- Control: `0/20` full 22-round Speck32/64 pairs match the differential.

Primitive : speck reduced round diff
Technique : C31: Reduced-Round (1-Round) Speck32/64 Differential Distinguisher
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c31_speck_reduced_round_diff.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import random

MASK16 = 0xFFFF


def ror16(x: int, r: int) -> int:
    return ((x >> r) | (x << (16 - r))) & MASK16


def rol16(x: int, r: int) -> int:
    return ((x << r) | (x >> (16 - r))) & MASK16


def speck32_round(x: int, y: int, k: int) -> tuple[int, int]:
    x = (ror16(x, 7) + y) & MASK16
    x ^= k
    y = rol16(y, 2) ^ x
    return x, y


def speck32_enc(x: int, y: int, rks: list[int]) -> tuple[int, int]:
    for k in rks:
        x, y = speck32_round(x, y, k)
    return x, y


def main():
    rng = random.Random(2026)
    trials = 20
    distinguished = 0
    full22_ctrl = 0

    for _ in range(trials):
        rks = [rng.getrandbits(16) for _ in range(22)]
        x = rng.getrandbits(16)
        y = rng.getrandbits(16)

        # 1-round Speck32/64: ROR7(0x0040) == 0x8000 -> prob-1 output diff (0x8000, 0x8000)
        a1, b1 = speck32_enc(x, y, rks[:1])
        a2, b2 = speck32_enc(x ^ 0x0040, y, rks[:1])
        if (a1 ^ a2) == 0x8000 and (b1 ^ b2) == 0x8000:
            distinguished += 1

        # Control: full 22-round Speck32/64 destroys the differential
        fa1, fb1 = speck32_enc(x, y, rks)
        fa2, fb2 = speck32_enc(x ^ 0x0040, y, rks)
        if (fa1 ^ fa2) == 0x8000 and (fb1 ^ fb2) == 0x8000:
            full22_ctrl += 1

    print(f"c31_speck_reduced_round_diff: distinguished={distinguished}/{trials}, full22_ctrl={full22_ctrl}/{trials}")
    assert distinguished == trials
    assert full22_ctrl == 0
    return {"distinguished": distinguished, "full22_ctrl": full22_ctrl}


if __name__ == "__main__":
    main()
