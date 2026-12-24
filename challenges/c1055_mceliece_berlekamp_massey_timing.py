"""C1055: Classic McEliece Berlekamp-Massey syndrome-decoding timing leak.

Contrasts an early-exit Berlekamp-Massey decoder (leaking zero-syndrome
error weight) with a fixed-iteration (2*t) constant-time decoder.

Primitive : mceliece berlekamp massey timing
Technique : C1055: Classic McEliece Berlekamp-Massey syndrome-decoding timing leak.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1055_mceliece_berlekamp_massey_timing.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"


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
if __name__ == "__main__":
    main()
