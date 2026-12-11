"""C656: Feldman VSS share substitution attack.

Verifies a Feldman VSS share f(i) against polynomial commitments C_k = g^{a_k} mod P
and detects a substituted share f(i) + 1.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P = 65537
G = 3


def feldman_verify(i: int, share: int, commitments: list[int]) -> bool:
    lhs = pow(G, share, P)
    rhs = 1
    for k, ck in enumerate(commitments):
        rhs = (rhs * pow(ck, pow(i, k, P - 1), P)) % P
    return lhs == rhs


def main() -> None:
    coeffs = [12, 34, 56]
    commitments = [pow(G, a, P) for a in coeffs]
    i = 2
    good_share = (coeffs[0] + coeffs[1] * i + coeffs[2] * i * i) % (P - 1)

    for _ in range(5):
        assert feldman_verify(i, good_share, commitments)

    guarded_bad = feldman_verify(i, (good_share + 1) % (P - 1), commitments)
    assert not guarded_bad
    assert hashlib.sha256(str(good_share).encode()).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
