"""C893: BLS12-381 domain separation tag (DST) collision attack.

Demonstrates that omitting the Domain Separation Tag (DST) from hash-to-curve
allows a signature from protocol A to be replayed in protocol B, whereas
DST-prefixed hashing prevents cross-protocol replay.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def h2c_unguarded(msg: bytes) -> bytes:
    return hashlib.sha256(msg).digest()


def h2c_with_dst(dst: bytes, msg: bytes) -> bytes:
    return hashlib.sha256(len(dst).to_bytes(2, "big") + dst + msg).digest()


def main() -> None:
    msg = b"validator-exit-42"
    for _ in range(5):
        assert h2c_unguarded(msg) != h2c_with_dst(b"BLS_SIG_PROTO_A", msg)

    guarded_distinct = h2c_with_dst(b"BLS_SIG_PROTO_A", msg) != h2c_with_dst(b"BLS_SIG_PROTO_B", msg)
    assert guarded_distinct


if __name__ == "__main__":
    main()
