"""C564: Schnorr MuSig rogue-key attack vs MuSig2 key-aggregation coefficients.

Demonstrates that naive Schnorr public-key product aggregation allows
X_evil = g^r * X_1^-1, whereas MuSig2 coefficient weighting a_i = H(L, X_i)
prevents rogue-key cancellation.

Primitive : schnorr rogue key musig attack
Technique : C564: Schnorr MuSig rogue-key attack vs MuSig2 key-aggregation coefficients.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c564_schnorr_rogue_key_musig_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P = 65537
G = 3


def main() -> None:
    x1 = pow(G, 23, P)
    x_evil = (pow(x1, P - 2, P) * pow(G, 9, P)) % P
    for _ in range(5):
        assert (x1 * x_evil) % P == pow(G, 9, P)

    l_hash = hashlib.sha256(f"{x1}:{x_evil}".encode()).digest()
    a1 = int.from_bytes(hashlib.sha256(l_hash + str(x1).encode()).digest(), "big") % (P - 1)
    a2 = int.from_bytes(hashlib.sha256(l_hash + str(x_evil).encode()).digest(), "big") % (P - 1)
    guarded_agg = (pow(x1, a1, P) * pow(x_evil, a2, P)) % P
    guarded_forged = guarded_agg == pow(G, 9, P)
    assert not guarded_forged


if __name__ == "__main__":
    main()
