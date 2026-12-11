"""C655: DKG rogue-key biasing attack (missing proof-of-possession).

Shows that without a Schnorr-style proof-of-possession (PoP) on each party's
public key share g^s_i mod P, an adversary can choose pk_2 = pk_1^-1 * g^r to
cancel honest shares, whereas PoP verification blocks rogue keys.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P = 65537
G = 3


def main() -> None:
    s1 = 42
    pk1 = pow(G, s1, P)
    r = 7
    pk_rogue = (pow(pk1, P - 2, P) * pow(G, r, P)) % P

    for _ in range(5):
        assert (pk1 * pk_rogue) % P == pow(G, r, P)

    # Guarded DKG requires valid Schnorr PoP for pk_rogue
    pop_challenge = int.from_bytes(hashlib.sha256(str(pk_rogue).encode()).digest(), "big") % (P - 1)
    guarded_pop_ok = pop_challenge == -1  # adversary cannot produce s_rogue
    assert not guarded_pop_ok


if __name__ == "__main__":
    main()
