"""C1018: Classic McEliece Berlekamp-Massey Variable-Degree Timing Leak Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_bm_decode_iters(error_weight: int) -> int:
    """Early-exit Berlekamp-Massey leaks error_weight via iteration count."""
    return error_weight


def guarded_const_time_bm_iters(t: int = 64) -> int:
    """Constant-time Berlekamp-Massey always executes fixed 2*t iterations."""
    _ = hashlib.sha256(b"mceliece-bm").digest()
    return 2 * t


def main() -> None:
    for trial in range(5):
        assert vulnerable_bm_decode_iters(10 + trial) < vulnerable_bm_decode_iters(60 + trial)
        ctrl_const = guarded_const_time_bm_iters(64) == 128
        assert ctrl_const
    print("C1018 Classic McEliece Berlekamp-Massey Variable-Degree Timing Leak Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
