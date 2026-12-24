#!/usr/bin/env python3
"""
C927: ElGamal Ciphertext Malleability Attack
============================================
In textbook ElGamal (c1, c2) = (g^k, m * pk^k), multiplying c2 by
alpha mod p yields a valid ciphertext for (m * alpha) mod p.
Control: MAC-authenticated ElGamal rejects malleated ciphertexts (0/5).

Primitive : elgamal ciphertext malleability
Technique : C927: ElGamal Ciphertext Malleability Attack
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c927_elgamal_ciphertext_malleability.py
Control   : MAC-authenticated ElGamal rejects malleated ciphertexts (0/5).
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4


def main() -> dict[str, int]:
    rng = seeded_rng(10927)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk = rng.randrange(2, Q)
        pk = pow(G, sk, P)
        k = rng.randrange(2, Q)
        m = rng.randrange(2, Q)
        alpha = 3

        c1 = pow(G, k, P)
        c2 = (m * pow(pk, k, P)) % P
        c2_mal = (c2 * alpha) % P
        m_dec = (c2_mal * pow(pow(c1, sk, P), -1, P)) % P
        if m_dec == (m * alpha) % P:
            recovered += 1

        mac_key = rng.randbytes(32)
        tag = hmac.new(mac_key, c1.to_bytes(8, "big") + c2.to_bytes(8, "big"), hashlib.sha256).digest()
        tag_mal = hmac.new(mac_key, c1.to_bytes(8, "big") + c2_mal.to_bytes(8, "big"), hashlib.sha256).digest()
        if hmac.compare_digest(tag, tag_mal):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C927 ElGamal Ciphertext Malleability: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
