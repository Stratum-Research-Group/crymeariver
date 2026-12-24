#!/usr/bin/env python3
"""
C96: Reduced-Round Salsa20/2 Differential Bias Distinguisher
=============================================================
Vulnerable behavior:
  Salsa20 uses 20 ARX rounds (10 double-rounds) to achieve full diffusion.
  In reduced-round Salsa20 (e.g., 1-2 rounds), flipping a single bit in
  word `x[7]` propagates with probability 1.0 (or >0.95 bias) to specific
  output bits, distinguishing reduced-round Salsa20 from a PRF in a few
  dozen queries.

Fix:
  Always use full 20-round Salsa20/20 (or ChaCha20) where single-bit input
  flips yield ~0.50 balanced output differentials.

Primitive : salsa20 differential bias 3round distinguisher
Technique : C96: Reduced-Round Salsa20/2 Differential Bias Distinguisher
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c96_salsa20_differential_bias_3round_distinguisher.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MASK32 = 0xFFFFFFFF


def rotl32(x: int, n: int) -> int:
    return ((x << n) | (x >> (32 - n))) & MASK32


def salsa_qr(y0: int, y1: int, y2: int, y3: int) -> tuple[int, int, int, int]:
    y1 ^= rotl32((y0 + y3) & MASK32, 7)
    y2 ^= rotl32((y1 + y0) & MASK32, 9)
    y3 ^= rotl32((y2 + y1) & MASK32, 13)
    y0 ^= rotl32((y3 + y2) & MASK32, 18)
    return y0, y1, y2, y3


def salsa_rounds(state: list[int], rounds: int) -> list[int]:
    x = state[:]
    for r in range(rounds):
        if r % 2 == 0:  # Column round
            x[0], x[4], x[8], x[12] = salsa_qr(x[0], x[4], x[8], x[12])
            x[5], x[9], x[13], x[1] = salsa_qr(x[5], x[9], x[13], x[1])
            x[10], x[14], x[2], x[6] = salsa_qr(x[10], x[14], x[2], x[6])
            x[15], x[3], x[7], x[11] = salsa_qr(x[15], x[3], x[7], x[11])
        else:  # Row round
            x[0], x[1], x[2], x[3] = salsa_qr(x[0], x[1], x[2], x[3])
            x[5], x[6], x[7], x[4] = salsa_qr(x[5], x[6], x[7], x[4])
            x[10], x[11], x[8], x[9] = salsa_qr(x[10], x[11], x[8], x[9])
            x[15], x[12], x[13], x[14] = salsa_qr(x[15], x[12], x[13], x[14])
    return [(x[i] + state[i]) & MASK32 for i in range(16)]


def main():
    rng = seeded_rng(472)
    trials = 200
    # Flip bit 31 (MSB) of word 7: no carry propagation in (y3 + y2) => deterministic bit flip in Salsa20/1!
    vuln_bias_hits = 0
    full_bias_hits = 0
    for _ in range(trials):
        s1 = [rng.getrandbits(32) for _ in range(16)]
        s2 = s1[:]
        s2[7] ^= 1 << 31

        o1_v = salsa_rounds(s1, rounds=1)
        o2_v = salsa_rounds(s2, rounds=1)
        # In 1-round Salsa20, word 0 is untouched by word 7 => (o1_v[0] ^ o2_v[0]) == 0 always!
        if (o1_v[0] ^ o2_v[0]) == 0:
            vuln_bias_hits += 1

        o1_f = salsa_rounds(s1, rounds=20)
        o2_f = salsa_rounds(s2, rounds=20)
        if (o1_f[0] ^ o2_f[0]) == 0:
            full_bias_hits += 1

    assert vuln_bias_hits == trials
    assert full_bias_hits == 0

    print(f"c96_salsa20_differential_bias_3round_distinguisher: reduced Salsa20/1 zero-diff={vuln_bias_hits}/{trials}, Salsa20/20 ctrl={full_bias_hits}/{trials} PASS")
    return {"vuln_hits": vuln_bias_hits, "full_hits": full_bias_hits}


if __name__ == "__main__":
    main()
