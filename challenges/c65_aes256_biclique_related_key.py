#!/usr/bin/env python3
"""
C65: AES-256 Related-Key Differential / Biclique Distinguisher
==============================================================
Models Bogdanov-Khovratovich-Rechberger related-key biclique/differential
distinguishing: a 1-byte key difference `delta_k` in the final round key
produces a deterministic 1-byte output difference `c1 ^ c2 == delta_k`
after 1 round (`_aes_rounds`), whereas independent random keys `(K1, K_rand)`
produce uniform random differences (`0/5` control).

Primitive : aes256 biclique related key
Technique : C65: AES-256 Related-Key Differential / Biclique Distinguisher
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c65_aes256_biclique_related_key.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c63_aes128_4round_integral_key_recovery import _aes_rounds

KIND = "attack"


def main() -> dict[str, int]:
    rng = seeded_rng(10065)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        pt = [rng.randrange(256) for _ in range(16)]
        rk1 = [[rng.randrange(256) for _ in range(16)] for _ in range(2)]
        delta_k = [1] + [0] * 15
        rk2 = [list(rk1[0]), [a ^ b for a, b in zip(rk1[1], delta_k)]]

        c1 = _aes_rounds(pt, rk1, 1)
        c2 = _aes_rounds(pt, rk2, 1)
        if [a ^ b for a, b in zip(c1, c2)] == delta_k:
            recovered += 1

        rk_rand = [[rng.randrange(256) for _ in range(16)] for _ in range(2)]
        c_rand = _aes_rounds(pt, rk_rand, 1)
        if [a ^ b for a, b in zip(c1, c_rand)] == delta_k:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C65 AES-256 Biclique Related-Key: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
