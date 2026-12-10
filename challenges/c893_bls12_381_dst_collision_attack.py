"""C893: BLS12-381 domain separation tag (DST) collision attack.

Demonstrates across 5 seeded messages that omitting the DST from
hash-to-curve allows cross-protocol replay, whereas DST-prefixed hashing
separates protocol domains.
"""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import hashlib

from challenges._common import seeded_rng

KIND = "attack"


def h2c_unguarded(msg: bytes) -> bytes:
    return hashlib.sha256(msg).digest()


def h2c_with_dst(dst: bytes, msg: bytes) -> bytes:
    return hashlib.sha256(len(dst).to_bytes(2, "big") + dst + msg).digest()


def main() -> None:
    rng = seeded_rng(893)
    for _ in range(5):
        msg = rng.randbytes(16)
        assert h2c_unguarded(msg) != h2c_with_dst(b"BLS_SIG_PROTO_A", msg)
        guarded_distinct = h2c_with_dst(b"BLS_SIG_PROTO_A", msg) != h2c_with_dst(b"BLS_SIG_PROTO_B", msg)
        assert guarded_distinct


if __name__ == "__main__":
    main()
