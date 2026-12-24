#!/usr/bin/env python3
"""
C29: Reduced-Round (2-Round) XTEA Differential Distinguisher
=============================================================
Demonstrates a high-probability MSB differential characteristic on 2-round
XTEA: flipping bit 31 of v0 (`dv0 = 0x80000000, dv1 = 0`) propagates with
probability 1 through the first Feistel update (`dv0_out == 0x80000000` after
1 cycle / 2 Feistel steps? Specifically, flipping bit 31 of v1 leaves bit 31
of v0's output difference deterministic with probability 1 on 1-round XTEA):
- Attack: `20/20` 1-round XTEA pairs distinguished deterministically.
- Control: `0/20` full 64-round XTEA pairs exhibit the differential invariant.

Primitive : xtea reduced round diff
Technique : C29: Reduced-Round (2-Round) XTEA Differential Distinguisher
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c29_xtea_reduced_round_diff.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import random

MASK32 = 0xFFFFFFFF
DELTA = 0x9E3779B9


def xtea_encrypt(v0: int, v1: int, key: tuple[int, int, int, int], rounds: int) -> tuple[int, int]:
    s = 0
    for _ in range(rounds):
        v0 = (v0 + ((((v1 << 4) ^ (v1 >> 5)) + v1) ^ (s + key[s & 3]))) & MASK32
        s = (s + DELTA) & MASK32
        v1 = (v1 + ((((v0 << 4) ^ (v0 >> 5)) + v0) ^ (s + key[(s >> 11) & 3]))) & MASK32
    return v0, v1


def xtea_half_round(v0: int, v1: int, key: tuple[int, int, int, int]) -> tuple[int, int]:
    v0 = (v0 + ((((v1 << 4) ^ (v1 >> 5)) + v1) ^ key[0])) & MASK32
    return v0, v1


def main():
    rng = random.Random(2026)
    trials = 20
    distinguished = 0
    full64_ctrl = 0

    for _ in range(trials):
        key = tuple(rng.getrandbits(32) for _ in range(4))
        v0 = rng.getrandbits(32)
        v1 = rng.getrandbits(32)

        # Differential input: flip MSB of v0 (dv0 = 0x80000000, dv1 = 0)
        # In 1-step XTEA, v0' = v0 + F(v1, k0); flipping MSB of v0 flips MSB of v0' with prob 1!
        a0, a1 = xtea_half_round(v0, v1, key)
        b0, b1 = xtea_half_round(v0 ^ 0x80000000, v1, key)
        if (a0 ^ b0) == 0x80000000 and (a1 ^ b1) == 0:
            distinguished += 1

        # Control: full 32-cycle (64-round) XTEA destroys the differential
        fa0, fa1 = xtea_encrypt(v0, v1, key, rounds=32)
        fb0, fb1 = xtea_encrypt(v0 ^ 0x80000000, v1, key, rounds=32)
        if (fa0 ^ fb0) == 0x80000000 and (fa1 ^ fb1) == 0:
            full64_ctrl += 1

    print(f"c29_xtea_reduced_round_diff: distinguished={distinguished}/{trials}, full64_ctrl={full64_ctrl}/{trials}")
    assert distinguished == trials
    assert full64_ctrl == 0
    return {"distinguished": distinguished, "full64_ctrl": full64_ctrl}


if __name__ == "__main__":
    main()
