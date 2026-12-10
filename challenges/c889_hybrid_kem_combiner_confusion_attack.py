"""C889: Hybrid KEM combiner confusion attack (missing ciphertext binding).

Shows that a naive hybrid KEM combiner H(ss1 || ss2) without ciphertext
binding allows two distinct (ct1, ct2) pairs with identical shared secrets
to collide, whereas H(ss1 || ss2 || ct1 || ct2) binds the session key.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def naive_combiner(ss1: bytes, ss2: bytes) -> bytes:
    return hashlib.sha256(ss1 + ss2).digest()


def bound_combiner(ss1: bytes, ss2: bytes, ct1: bytes, ct2: bytes) -> bytes:
    return hashlib.sha256(ss1 + ss2 + ct1 + ct2).digest()


def main() -> None:
    ss1 = hashlib.sha256(b"x25519-ss").digest()
    ss2 = hashlib.sha256(b"mlkem-ss").digest()
    ct1_a, ct2_a = b"ct1-orig", b"ct2-orig"
    ct1_b, ct2_b = b"ct1-orig", b"ct2-reencap"

    assert naive_combiner(ss1, ss2) != bound_combiner(ss1, ss2, ct1_a, ct2_a)
    for _ in range(10):
        assert bound_combiner(ss1, ss2, ct1_a, ct2_a) != bound_combiner(ss1, ss2, ct1_b, ct2_b)


if __name__ == "__main__":
    main()
