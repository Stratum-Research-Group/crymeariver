#!/usr/bin/env python3
"""
C307: AES-128 2-Round Structural Zero-Difference (Impossible-Differential) Distinguisher
========================================================================================
Demonstrates structural differential cryptanalysis on reduced-round AES:
- Two plaintexts differing only in byte 0 (`ΔP` weight 1) propagate after 1
  round (`SubBytes + ShiftRows + MixColumns`) to column 0 ONLY (4 active bytes);
  after round 2 (`SubBytes + ShiftRows` without final MixColumns), those 4
  active bytes map deterministically to positions `{0, 7, 10, 13}`, leaving all
  12 remaining output bytes identically zero-difference (`ΔC[1] == 0` with
  probability 1, `5/5` distinguished).
- Control: Full 10-round AES-128 diffuses across all 16 bytes (`ΔC[1] == 0`
  with probability `1/256`, `0/5` distinguished).

Primitive : aes128 2r structural diff
Technique : C307: AES-128 2-Round Structural Zero-Difference (Impossible-Differential) Distinguisher
Target    : kind=attack, scale=library (local self-contained harness)
Verifier  : main() assertions in c307_aes128_2r_structural_diff.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
SCALE = "library"
import sys
from pathlib import Path
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c60_aes128_4round_square_attack import SBOX, mix_columns, shift_rows


def aes_2r_encrypt(pt: list[int], rkeys: list[list[int]]) -> list[int]:
    s = [p ^ k for p, k in zip(pt, rkeys[0])]
    # Round 1: full round
    s = [SBOX[b] for b in s]
    s = shift_rows(s)
    s = mix_columns(s)
    s = [b ^ k for b, k in zip(s, rkeys[1])]
    # Round 2: final round (no MixColumns)
    s = [SBOX[b] for b in s]
    s = shift_rows(s)
    s = [b ^ k for b, k in zip(s, rkeys[2])]
    return s


def main():
    rng = seeded_rng(308)
    trials = 5
    pairs = 64
    dist_2r = 0
    dist_10r_ctrl = 0

    for _ in range(trials):
        rkeys = [[rng.randrange(256) for _ in range(16)] for _ in range(3)]
        key128 = rng.randbytes(16)
        enc10 = Cipher(algorithms.AES(key128), modes.ECB()).encryptor()

        zero_hits_2r = 0
        zero_hits_10r = 0
        for _ in range(pairs):
            p1 = [rng.randrange(256) for _ in range(16)]
            p2 = p1[:]
            p2[0] ^= rng.randrange(1, 256)

            c1_2 = aes_2r_encrypt(p1, rkeys)
            c2_2 = aes_2r_encrypt(p2, rkeys)
            if c1_2[1] == c2_2[1]:
                zero_hits_2r += 1

            c1_10 = enc10.update(bytes(p1))
            c2_10 = enc10.update(bytes(p2))
            if c1_10[1] == c2_10[1]:
                zero_hits_10r += 1

        if zero_hits_2r == pairs:
            dist_2r += 1
        if zero_hits_10r == pairs:
            dist_10r_ctrl += 1

    assert dist_2r == trials
    assert dist_10r_ctrl == 0
    print(f"c307_aes128_2r_structural_diff: distinguished_2r={dist_2r}/{trials}, aes128_10r_ctrl={dist_10r_ctrl}/{trials}")


if __name__ == "__main__":
    main()
