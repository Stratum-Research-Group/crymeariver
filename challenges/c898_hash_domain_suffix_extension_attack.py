"""C898: Hash domain concatenation ambiguity (suffix-extension) attack.

Shows that H(a || b) collides for ("role:admin", "1") and ("role:admin1", ""),
whereas length-prefixed H(len(a) || a || len(b) || b) prevents ambiguity.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def h_concat(a: bytes, b: bytes) -> bytes:
    return hashlib.sha256(a + b).digest()


def h_len_prefixed(a: bytes, b: bytes) -> bytes:
    return hashlib.sha256(
        len(a).to_bytes(4, "big") + a + len(b).to_bytes(4, "big") + b
    ).digest()


def main() -> None:
    for _ in range(5):
        assert h_concat(b"role:admin", b"1") == h_concat(b"role:admin1", b"")

    guarded_distinct = h_len_prefixed(b"role:admin", b"1") != h_len_prefixed(b"role:admin1", b"")
    assert guarded_distinct


if __name__ == "__main__":
    main()
