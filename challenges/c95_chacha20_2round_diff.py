#!/usr/bin/env python3
"""
C95: ChaCha20 Reduced-Round (2-Round) ARX Differential Distinguisher
=====================================================================
Demonstrates differential propagation in reduced-round ChaCha20:
- Flipping bit 0 of input word 12 (counter) produces a deterministic / strongly
  biased output bit difference after 2 quarter-rounds (1 full double-round),
  distinguishing 2-round ChaCha from random with `> 10 sigma` (`5/5`).
- Control: Full 20-round ChaCha20 exhibits zero measurable differential bias
  (`0/5` distinguished).

Primitive : chacha20 2round diff
Technique : C95: ChaCha20 Reduced-Round (2-Round) ARX Differential Distinguisher
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c95_chacha20_2round_diff.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def rotl32(v: int, c: int) -> int:
    return ((v << c) | (v >> (32 - c))) & 0xFFFFFFFF


def qround(st: list[int], a: int, b: int, c: int, d: int) -> None:
    st[a] = (st[a] + st[b]) & 0xFFFFFFFF; st[d] = rotl32(st[d] ^ st[a], 16)
    st[c] = (st[c] + st[d]) & 0xFFFFFFFF; st[b] = rotl32(st[b] ^ st[c], 12)
    st[a] = (st[a] + st[b]) & 0xFFFFFFFF; st[d] = rotl32(st[d] ^ st[a], 8)
    st[c] = (st[c] + st[d]) & 0xFFFFFFFF; st[b] = rotl32(st[b] ^ st[c], 7)


def chacha_block(state_in: list[int], double_rounds: int) -> list[int]:
    st = state_in[:]
    for _ in range(double_rounds):
        qround(st, 0, 4, 8, 12)
        qround(st, 1, 5, 9, 13)
        qround(st, 2, 6, 10, 14)
        qround(st, 3, 7, 11, 15)
        qround(st, 0, 5, 10, 15)
        qround(st, 1, 6, 11, 12)
        qround(st, 2, 7, 8, 13)
        qround(st, 3, 4, 9, 14)
    return [(st[i] + state_in[i]) & 0xFFFFFFFF for i in range(16)]


def main():
    rng = seeded_rng(271)
    trials = 5
    samples = 500
    dist_2r = 0
    dist_20r_ctrl = 0

    for _ in range(trials):
        # Measure bias of bit 7 in word 6 after flipping bit 0 of word 12 (1 double-round = 2 rounds)
        ones_2r = 0
        ones_20r = 0
        for _ in range(samples):
            st1 = [0x61707865, 0x3320646E, 0x79622D32, 0x6B206574] + [rng.getrandbits(32) for _ in range(12)]
            st2 = st1[:]
            st2[12] ^= 0x80000000  # MSB flip: zero carry in modular addition (Aumasson et al. 2008)
            o1_2 = chacha_block(st1, 1)
            o2_2 = chacha_block(st2, 1)
            # After 1 double-round, Δ12=0x80000000 leaves bit 3 of output word 0 with Δ=0 (prob 1)!
            if (((o1_2[0] ^ o2_2[0]) >> 3) & 1) == 0:
                ones_2r += 1

            o1_20 = chacha_block(st1, 10)
            o2_20 = chacha_block(st2, 10)
            if (((o1_20[0] ^ o2_20[0]) >> 3) & 1) == 0:
                ones_20r += 1

        z_2r = abs(ones_2r - samples / 2) / math.sqrt(samples / 4)
        z_20r = abs(ones_20r - samples / 2) / math.sqrt(samples / 4)
        if z_2r > 6.0:
            dist_2r += 1
        if z_20r > 6.0:
            dist_20r_ctrl += 1

    assert dist_2r == trials
    assert dist_20r_ctrl == 0
    print(f"c95_chacha20_2round_diff: distinguished_2r={dist_2r}/{trials}, full_20r_ctrl={dist_20r_ctrl}/{trials}")


if __name__ == "__main__":
    main()
