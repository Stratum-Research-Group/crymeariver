"""C455: BLS12-381 naive rogue-key aggregation vs hash-coefficient weighting.

Demonstrates that naive product aggregation allows pk_rogue = pk_1^-1 * g^r
to cancel pk_1, whereas Delacroix-style weighting a_i = H(pk_i, pk_set)
prevents cancellation.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P = 65537
G = 3


def main() -> None:
    pk1 = pow(G, 19, P)
    pk_rogue = (pow(pk1, P - 2, P) * pow(G, 5, P)) % P
    for _ in range(5):
        assert (pk1 * pk_rogue) % P == pow(G, 5, P)

    a1 = int.from_bytes(hashlib.sha256(f"1:{pk1}:{pk_rogue}".encode()).digest(), "big") % (P - 1)
    a2 = int.from_bytes(hashlib.sha256(f"2:{pk1}:{pk_rogue}".encode()).digest(), "big") % (P - 1)
    guarded_agg = (pow(pk1, a1, P) * pow(pk_rogue, a2, P)) % P
    guarded_forged = guarded_agg == pow(G, 5, P)
    assert not guarded_forged


if __name__ == "__main__":
    main()
