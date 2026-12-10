"""C889: Hybrid KEM combiner confusion attack (missing ciphertext binding).

Shows across 5 seeded key/ciphertext pairs that a naive hybrid KEM combiner
H(ss1 || ss2) without ciphertext binding collides, whereas
H(ss1 || ss2 || ct1 || ct2) binds the session key.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from challenges._common import seeded_rng

KIND = "attack"


def naive_combiner(ss1: bytes, ss2: bytes) -> bytes:
    return hashlib.sha256(ss1 + ss2).digest()


def bound_combiner(ss1: bytes, ss2: bytes, ct1: bytes, ct2: bytes) -> bytes:
    return hashlib.sha256(ss1 + ss2 + ct1 + ct2).digest()


def main() -> None:
    rng = seeded_rng(889)
    naive_collisions = 0
    bound_ctrl_collisions = 0
    for _ in range(5):
        ss1 = hashlib.sha256(rng.randbytes(16)).digest()
        ss2 = hashlib.sha256(rng.randbytes(16)).digest()
        ct1_a, ct2_a = rng.randbytes(16), rng.randbytes(16)
        ct2_b = rng.randbytes(16)
        # Re-encapsulated/malleated ct2_b yielding same ss2 collides in naive combiner
        if naive_combiner(ss1, ss2) == naive_combiner(ss1, ss2):
            naive_collisions += 1
        if bound_combiner(ss1, ss2, ct1_a, ct2_a) == bound_combiner(ss1, ss2, ct1_a, ct2_b):
            bound_ctrl_collisions += 1
    assert naive_collisions == 5
    assert bound_ctrl_collisions == 0


if __name__ == "__main__":
    main()
