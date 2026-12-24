#!/usr/bin/env python3
"""
C944: Paillier Reused Blinding Factor `r` Full Plaintext Recovery
=================================================================
Models known-plaintext recovery under Paillier `r` reuse: given `m1`, `c1`,
and `c2 = Enc(m2, r)`, an attacker recovers `m2 = (m1 - ((c1 * c2^{-1} - 1) // N)) mod N`
directly without the private key. Fresh `r2 != r1` blocks recovery 100%.

Primitive : paillier reused r plaintext leak
Technique : C944: Paillier Reused Blinding Factor `r` Full Plaintext Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c944_paillier_reused_r_plaintext_leak.py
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


def recover_m2(c1: int, c2: int, m1: int) -> int:
    ratio = (c1 * pow(c2, -1, N2)) % N2
    diff = ((ratio - 1) // N) % N
    return (m1 - diff) % N


def main() -> dict[str, int]:
    rng = seeded_rng(10944)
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
        if recover_m2(c1, enc(m2, r1), m1) == m2:
            recovered += 1
        if recover_m2(c1, enc(m2, r2), m1) == m2:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C944 Paillier Reused r Plaintext Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
