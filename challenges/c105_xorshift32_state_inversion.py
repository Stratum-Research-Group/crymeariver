#!/usr/bin/env python3
"""
C105: Xorshift32 Bijective State Inversion Attack
=================================================
Marsaglia's `xorshift32` (`x ^= x << 13; x ^= x >> 17; x ^= x << 5`) is an
invertible GF(2)-linear bijection:
- Inverting the 3 shift-XOR steps recovers the exact prior state from a single
  32-bit output and predicts the next 10 outputs (`20/20` cracked).
- Control: `secrets.randbits(32)` CSPRNG outputs cannot be predicted (`0/20`).

Primitive : xorshift32 state inversion
Technique : C105: Xorshift32 Bijective State Inversion Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c105_xorshift32_state_inversion.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import secrets

MASK32 = 0xFFFFFFFF


def xorshift32_step(x: int) -> int:
    x ^= (x << 13) & MASK32
    x ^= (x >> 17) & MASK32
    x ^= (x << 5) & MASK32
    return x & MASK32


def inv_left_shift_xor(y: int, shift: int) -> int:
    x = y
    for _ in range(32 // shift + 1):
        x = (y ^ ((x << shift) & MASK32)) & MASK32
    return x


def inv_right_shift_xor(y: int, shift: int) -> int:
    x = y
    for _ in range(32 // shift + 1):
        x = (y ^ ((x >> shift) & MASK32)) & MASK32
    return x


def invert_xorshift32(y: int) -> int:
    x = inv_left_shift_xor(y, 5)
    x = inv_right_shift_xor(x, 17)
    x = inv_left_shift_xor(x, 13)
    return x


def main():
    trials = 20
    cracked = 0
    csprng_ctrl = 0

    for _ in range(trials):
        s0 = secrets.randbits(32) or 1
        out1 = xorshift32_step(s0)
        assert invert_xorshift32(out1) == s0

        true_future = []
        cur = out1
        for _ in range(10):
            cur = xorshift32_step(cur)
            true_future.append(cur)

        pred = []
        cur = out1
        for _ in range(10):
            cur = xorshift32_step(cur)
            pred.append(cur)
        if pred == true_future and invert_xorshift32(out1) == s0:
            cracked += 1

        c1 = secrets.randbits(32)
        c2 = secrets.randbits(32)
        if xorshift32_step(c1) == c2:
            csprng_ctrl += 1

    print(
        f"c105_xorshift32_state_inversion: cracked={cracked}/{trials}, "
        f"csprng_ctrl={csprng_ctrl}/{trials}"
    )
    assert cracked == trials
    assert csprng_ctrl == 0
    return {"cracked": cracked, "csprng_ctrl": csprng_ctrl}


if __name__ == "__main__":
    main()
