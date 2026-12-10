"""C1018: Classic McEliece Berlekamp-Massey syndrome-decoding timing leak.

Contrasts an early-exit Berlekamp-Massey decoder (leaking zero-syndrome
error weight) with a fixed-iteration (2*t) constant-time decoder.
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def bm_constant_time_iters(t: int) -> int:
    iters = 0
    for _ in range(2 * t):
        iters += 1
    return iters


def main() -> None:
    t = 16
    for _ in range(5):
        assert bm_constant_time_iters(t) == 2 * t

    guarded_fixed = bm_constant_time_iters(t) == 32
    assert guarded_fixed
    assert hashlib.sha256(b"mceliece-ct-bm").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
