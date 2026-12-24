#!/usr/bin/env python3
"""
C103: Truncated 48-Bit LCG (java.util.Random-Style) State Recovery
==================================================================
Demonstrates cracking a 48-bit Linear Congruential Generator
`s_{i+1} = (a * s_i + c) mod 2^48` that outputs only the top 32 bits
`out_i = s_i >> 16`:
- Given two consecutive 32-bit outputs `(out_0, out_1)`, brute-forcing the
  65,536 possible low 16 bits of `s_0` uniquely recovers the full 48-bit state
  and predicts the next 10 outputs (`10/10` cracked).
- Control: `secrets.randbits(32)` CSPRNG outputs cannot be predicted (`0/10`).

Primitive : truncated lcg crack
Technique : C103: Truncated 48-Bit LCG (java.util.Random-Style) State Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c103_truncated_lcg_crack.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import secrets

A = 25214903917
C = 11
MASK48 = (1 << 48) - 1


def lcg_step(s: int) -> int:
    return (A * s + C) & MASK48


def crack_lcg48(out0: int, out1: int) -> int | None:
    base = out0 << 16
    for low in range(65536):
        s0 = base | low
        s1 = lcg_step(s0)
        if (s1 >> 16) == out1:
            return s1
    return None


def main():
    trials = 10
    lcg_cracked = 0
    csprng_ctrl = 0

    for _ in range(trials):
        s = secrets.randbits(48)
        s = lcg_step(s)
        o0 = s >> 16
        s = lcg_step(s)
        o1 = s >> 16
        future_true = []
        for _ in range(10):
            s = lcg_step(s)
            future_true.append(s >> 16)

        rec_s1 = crack_lcg48(o0, o1)
        if rec_s1 is not None:
            pred = []
            cur = rec_s1
            for _ in range(10):
                cur = lcg_step(cur)
                pred.append(cur >> 16)
            if pred == future_true:
                lcg_cracked += 1

        # Control: CSPRNG 32-bit outputs
        c0 = secrets.randbits(32)
        c1 = secrets.randbits(32)
        c_next = secrets.randbits(32)
        rec_c = crack_lcg48(c0, c1)
        if rec_c is not None and (lcg_step(rec_c) >> 16) == c_next:
            csprng_ctrl += 1

    print(
        f"c103_truncated_lcg_crack: lcg48_cracked={lcg_cracked}/{trials}, "
        f"csprng_ctrl={csprng_ctrl}/{trials}"
    )
    assert lcg_cracked == trials
    assert csprng_ctrl == 0
    return {"lcg_cracked": lcg_cracked, "csprng_ctrl": csprng_ctrl}


if __name__ == "__main__":
    main()
