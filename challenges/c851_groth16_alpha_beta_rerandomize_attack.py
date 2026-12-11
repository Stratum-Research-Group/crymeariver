"""C606: Groth16 proof rerandomization malleability attack.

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

    # Bound nullifier hashes canonical public input + vk tag, rejecting second spend of rerandomized proof
    pub_nullifier = hashlib.sha256(b"nullifier:vk:pub_x").digest()
    spent = {pub_nullifier}
    guarded_replay_accepted = pub_nullifier not in spent
    assert not guarded_replay_accepted
    assert hashlib.sha256(f"{a}:{b}".encode()).digest() != hashlib.sha256(f"{a_prime}:{b_prime}".encode()).digest()


if __name__ == "__main__":
    main()
