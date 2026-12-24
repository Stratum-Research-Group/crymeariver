"""C156: SHA-256 Merkle tree second-preimage attack + RFC 6962 MTH.

Verifies RFC 6962 Section 2.1 Merkle Tree Hash (MTH) domain separation
(0x00 for leaves, 0x01 for internal nodes) across 5 seeded leaf pairs,
blocking 2-leaf vs 1-leaf second-preimage collisions.

Primitive : sha256 merkle second preimage attack
Technique : C156: SHA-256 Merkle tree second-preimage attack + RFC 6962 MTH.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c156_sha256_merkle_second_preimage_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from challenges._common import seeded_rng

KIND = "attack"


def mth_leaf(d: bytes) -> bytes:
    return hashlib.sha256(b"\x00" + d).digest()


def mth_node(left: bytes, right: bytes) -> bytes:
    return hashlib.sha256(b"\x01" + left + right).digest()


def main() -> None:
    # RFC 6962 empty tree MTH({}) = SHA-256("")
    assert hashlib.sha256(b"").hexdigest() == "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"

    rng = seeded_rng(1050)
    for _ in range(5):
        a, b = rng.randbytes(16), rng.randbytes(16)
        ha, hb = hashlib.sha256(a).digest(), hashlib.sha256(b).digest()
        assert hashlib.sha256(ha + hb).digest() != mth_node(mth_leaf(a), mth_leaf(b))
        guarded_2leaf = mth_node(mth_leaf(a), mth_leaf(b))
        guarded_1leaf = mth_leaf(mth_leaf(a) + mth_leaf(b))
        guarded_collision = guarded_2leaf == guarded_1leaf
        assert not guarded_collision


if __name__ == "__main__":
    main()
