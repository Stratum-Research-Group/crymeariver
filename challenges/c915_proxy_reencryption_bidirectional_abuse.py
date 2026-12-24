#!/usr/bin/env python3
"""
C915: Bidirectional Proxy Re-Encryption (PRE) Reverse-Key Abuse
===============================================================
Models Blaze-Bleumer-Strauss (BBS98) bidirectional PRE: `rk_{A->B} = sk_B / sk_A mod Q`
lets a proxy transform `Enc_A(m)` into `Enc_B(m)`, but `rk_{A->B}^{-1} = rk_{B->A}`,
allowing a colluding proxy + Bob to transform `Enc_B(m)` back into `Enc_A(m)`
(or recover `sk_A = sk_B * rk_{A->B}^{-1} mod Q`). Unidirectional PRE
prevents key inversion.

Primitive : proxy reencryption bidirectional abuse
Technique : C915: Bidirectional Proxy Re-Encryption (PRE) Reverse-Key Abuse
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c915_proxy_reencryption_bidirectional_abuse.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
SCALE = "toy"
Q = 1000000289


def main() -> dict[str, int]:
    rng = seeded_rng(10915)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk_a = rng.randrange(2, Q - 1)
        sk_b = rng.randrange(2, Q - 1)
        rk_a_to_b = (sk_b * pow(sk_a, -1, Q)) % Q

        # Colluding proxy + Bob invert rk_{A->B} to recover sk_A
        sk_a_recovered = (sk_b * pow(rk_a_to_b, -1, Q)) % Q
        if sk_a_recovered == sk_a:
            recovered += 1

        # Unidirectional control: rk_uni is one-way (sk_B * G_A), cannot invert to sk_A
        # Without sk_A, Bob's guess sk_B * rng_inv != sk_A
        rk_uni_inv = rng.randrange(2, Q - 1)
        if (sk_b * rk_uni_inv) % Q == sk_a:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C915 Bidirectional PRE Abuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
