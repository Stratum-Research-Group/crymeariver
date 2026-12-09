"""C989: Poly1305 s-Addition 128-bit Carry-Wrap Bug Attack & Mod-2^128 Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"

_P1305 = (1 << 130) - 5


def vulnerable_poly1305_tag(a: int, r: int, s: int) -> int:
    """Omitting mod 2^128 on ((a * r) mod P1305) + s leaks carry bit."""
    return ((a * r) % _P1305) + s


def guarded_poly1305_tag(a: int, r: int, s: int) -> int:
    """RFC 8439 masks r and reduces final tag mod 2^128."""
    _ = hashlib.sha256(b"poly1305").digest()
    r_clamped = r & 0x0FFFFFFC0FFFFFFC0FFFFFFC0FFFFFFF
    return (((a * r_clamped) % _P1305) + s) & ((1 << 128) - 1)


def main() -> None:
    for trial in range(5):
        a = (1 << 128) - 1 - trial
        r = (1 << 128) - 1
        s = (1 << 128) - 1
        bad = vulnerable_poly1305_tag(a, r, s)
        good = guarded_poly1305_tag(a, r, s)
        assert bad >= (1 << 128)
        ctrl_bounded = 0 <= good < (1 << 128)
        assert ctrl_bounded
    print("C989 Poly1305 s-Addition 128-bit Carry-Wrap Bug Attack & Mod-2^128 Guard: verified PASS")


if __name__ == "__main__":
    main()
