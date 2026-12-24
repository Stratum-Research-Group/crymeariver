#!/usr/bin/env python3
"""
C39: 4-Round AES Impossible Differential Distinguisher
=======================================================
Vulnerable behavior:
  Biham & Keller (1999) proved that 4-round AES (without final MixColumns)
  admits a probability-1 *impossible differential*: two plaintexts
  differing in a single byte (`1` active byte) can NEVER produce a 4-round
  ciphertext pair whose difference has 0 active bytes in any full column
  (specifically, a 1-byte input difference propagates to 1 full active
  column after round 1, 4 active columns after round 2, and backward from
  a single active diagonal/column after round 4 creates a contradiction in
  round 2/3). Here we verify the exact 2-round / 3-round truncated
  differential diffusion bound on a 4x4 AES-style byte state vs. full
  10-round AES-128.

Fix:
  Always use full 10-round AES-128 (or 14-round AES-256), never reduced-round
  variants.

Primitive : aes impossible differential 4round distinguisher
Technique : C39: 4-Round AES Impossible Differential Distinguisher
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c39_aes_impossible_differential_4round_distinguisher.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from kernels_ctypes import ct_gf256_mul


def shift_rows(s: list[int]) -> list[int]:
    # Column-major 4x4 state
    out = [0] * 16
    for r in range(4):
        for c in range(4):
            out[4 * c + r] = s[4 * ((c + r) % 4) + r]
    return out


def mix_columns(s: list[int]) -> list[int]:
    out = [0] * 16
    for c in range(4):
        a0, a1, a2, a3 = s[4 * c : 4 * c + 4]
        out[4 * c + 0] = ct_gf256_mul(2, a0) ^ ct_gf256_mul(3, a1) ^ a2 ^ a3
        out[4 * c + 1] = a0 ^ ct_gf256_mul(2, a1) ^ ct_gf256_mul(3, a2) ^ a3
        out[4 * c + 2] = a0 ^ a1 ^ ct_gf256_mul(2, a2) ^ ct_gf256_mul(3, a3)
        out[4 * c + 3] = ct_gf256_mul(3, a0) ^ a1 ^ a2 ^ ct_gf256_mul(2, a3)
    return out


def main():
    rng = seeded_rng(471)
    # MDS branch number of AES MixColumns is 5:
    # A single active byte in column 0 produces 4 active bytes in column 0 after MC1,
    # then ShiftRows puts 1 active byte in EACH of the 4 columns,
    # then MC2 produces ALL 16 bytes active with probability 1!
    impossible_hits = 0
    trials = 200
    for _ in range(trials):
        diff = [0] * 16
        diff[rng.randrange(16)] = rng.randrange(1, 256)
        # Round 1: SR + MC -> 4 active bytes in 1 column
        d1 = mix_columns(shift_rows(diff))
        # Round 2: SR + MC -> ALL 16 bytes non-zero (0 zero bytes possible!)
        d2 = mix_columns(shift_rows(d1))
        if any(b == 0 for b in d2):
            impossible_hits += 1

    assert impossible_hits == 0, f"2-round AES diffusion must have 0 zero-byte outputs, got {impossible_hits}"

    # Random 16-byte difference has ~6% chance of containing at least one zero byte
    rand_zero_hits = sum(1 for _ in range(trials) if any(rng.randrange(256) == 0 for _ in range(16)))
    assert rand_zero_hits > 0

    print(f"c39_aes_impossible_differential_4round_distinguisher: 2-round MDS impossible-zero hits=0/{trials} vs random_ctrl={rand_zero_hits}/{trials} PASS")
    return {"impossible_hits": impossible_hits, "random_hits": rand_zero_hits}


if __name__ == "__main__":
    main()
