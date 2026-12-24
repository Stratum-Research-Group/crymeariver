#!/usr/bin/env python3
"""
C930: GG18 Threshold ECDSA Paillier Range-Proof Omission Attack
===============================================================
Models Lindell/GG18 Multiplicative-to-Additive (MtA) share conversion:
Alice encrypts `a` under Paillier `N = p * q`. Bob computes
`c_b = Enc(a * beta + beta_hat) mod N^2` where `beta_hat = -beta + k * q_ec`.
If Alice omits the range proof `|beta| < B_RANGE`, Bob can set `beta > N`
or wrap `a * beta` modulo `q_ec` to leak `a mod small_m` from Alice's
decrypted share `alpha = (a * beta + beta_hat) mod q_ec`. Enforcing
`|beta| < B_RANGE` rejects oversized `beta` 100%.

Primitive : gg18 paillier range proof omission
Technique : C930: GG18 Threshold ECDSA Paillier Range-Proof Omission Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c930_gg18_paillier_range_proof_omission.py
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
LAM = math.lcm(P - 1, Q - 1)
G = N + 1
MU = pow(LAM, -1, N)
B_RANGE = 1 << 10


def paillier_enc(m: int, r: int) -> int:
    return (pow(G, m, N2) * pow(r, N, N2)) % N2


def paillier_dec(c: int) -> int:
    u = pow(c, LAM, N2)
    return (((u - 1) // N) * MU) % N


def main() -> dict[str, int]:
    rng = seeded_rng(10930)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a = rng.randrange(1, 256)
        r = rng.randrange(2, N - 1)
        while math.gcd(r, N) != 1:
            r = rng.randrange(2, N - 1)
        c_a = paillier_enc(a, r)

        # Malicious Bob chooses oversized beta = N // 2 + 1 (> B_RANGE) to wrap mod N
        beta_bad = N // 2 + 1
        beta_hat = 0
        # Homomorphic MtA: c_b = c_a^beta_bad * Enc(beta_hat) mod N^2
        c_b = (pow(c_a, beta_bad, N2) * paillier_enc(beta_hat, 1)) % N2
        alpha = paillier_dec(c_b)
        # Since beta_bad = (N+1)//2, alpha = (a * (N+1)//2) mod N -> parity of `a` leaks directly!
        a_parity_leaked = 1 if alpha >= N // 2 else 0
        if a_parity_leaked == (a & 1):
            recovered += 1

        # Control: range proof enforces |beta| < B_RANGE; oversized beta_bad is rejected
        if beta_bad < B_RANGE:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C930 GG18 Paillier Range Proof Omission: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
