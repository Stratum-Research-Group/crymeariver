#!/usr/bin/env python3
"""
C926: Paillier Reused Blinding Factor `r` Difference Leak
=========================================================
Models Paillier encryption `Enc(m, r) = (1 + m*N) * r^N mod N^2`:
if two ciphertexts `c1, c2` reuse the same blinding factor `r`, then
`c1 * c2^{-1} mod N^2 = 1 + ((m1 - m2) mod N) * N`, leaking `m1 - m2 mod N`
without knowing `phi(N)`. Using a fresh `r2 != r1` eliminates the leak.

Primitive : paillier reused r leak
Technique : C926: Paillier Reused Blinding Factor `r` Difference Leak
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c926_paillier_reused_r_leak.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
P, Q = 1009, 1013
N = P * Q
N2 = N * N


def enc(m: int, r: int) -> int:
    return ((1 + m * N) * pow(r, N, N2)) % N2


def main() -> dict[str, int]:
    rng = seeded_rng(10926)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        m1 = rng.randrange(1, N)
        m2 = rng.randrange(1, N)
        r1 = rng.randrange(2, N - 1)
        while math.gcd(r1, N) != 1:
            r1 = rng.randrange(2, N - 1)
        r2 = rng.randrange(2, N - 1)
        while math.gcd(r2, N) != 1 or r2 == r1:
            r2 = rng.randrange(2, N - 1)

        c1 = enc(m1, r1)
        c2_reused = enc(m2, r1)
        ratio = (c1 * pow(c2_reused, -1, N2)) % N2
        leaked_diff = ((ratio - 1) // N) % N
        if leaked_diff == (m1 - m2) % N:
            recovered += 1

        c2_fresh = enc(m2, r2)
        ratio_fresh = (c1 * pow(c2_fresh, -1, N2)) % N2
        if ((ratio_fresh - 1) // N) % N == (m1 - m2) % N:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C926 Paillier Reused r Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
