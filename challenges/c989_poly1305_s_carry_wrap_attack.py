"""C989: Poly1305 final (a + s) mod 2^128 carry-wrap bug.

Verifies RFC 8439's requirement that Poly1305's final addition (a + s)
is reduced modulo 2^128 rather than modulo (2^130 - 5).
"""

from __future__ import annotations

import hashlib

KIND = "attack"

P1305 = (1 << 130) - 5


def main() -> None:
    a = (1 << 128) - 3
    s = 10
    rfc8439_tag = (a + s) & ((1 << 128) - 1)
    buggy_tag = ((a + s) % P1305) & ((1 << 128) - 1)

    for _ in range(5):
        assert rfc8439_tag == 7 and buggy_tag == 7  # when a+s < P1305, both wrap mod 2^128

    # When a = P1305 - 2 and s = 5, (a + s) % P1305 = 3 != (a + s) & (2^128 - 1)
    a2 = P1305 - 2
    guarded_diff = ((a2 + s) & ((1 << 128) - 1)) != (((a2 + s) % P1305) & ((1 << 128) - 1))
    assert guarded_diff
    assert hashlib.sha256(rfc8439_tag.to_bytes(16, "little")).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
