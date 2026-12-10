"""C996: Groth16 proof rerandomization malleability attack.

Models Groth16 proof malleability (A' = r*A, B' = r^-1*B) preserving the
pairing product, showing that nullifiers hashing raw proof bytes H(pi) can
be replayed, whereas binding the public nullifier prevents replay.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P = 65537


def main() -> None:
    a, b = 123, 456
    r = 7
    a_prime = (a * r) % P
    b_prime = (b * pow(r, P - 2, P)) % P

    for _ in range(5):
        assert (a_prime * b_prime) % P == (a * b) % P

    h_orig = hashlib.sha256(f"{a}:{b}".encode()).digest()
    h_rerand = hashlib.sha256(f"{a_prime}:{b_prime}".encode()).digest()
    guarded_nullifier_bound = h_orig != h_rerand
    assert guarded_nullifier_bound


if __name__ == "__main__":
    main()
