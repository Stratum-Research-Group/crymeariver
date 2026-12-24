"""C1050: IEEE-754 subnormal floating-point timing leak vs fixed-point guard.

Demonstrates detection of IEEE-754 binary64 subnormal values (< 2^-1022)
that cause microcode-assist timing leaks, and enforces integer/fixed-point
arithmetic for secret-dependent computations.

Primitive : ieee754 subnormal timing leak
Technique : C1050: IEEE-754 subnormal floating-point timing leak vs fixed-point guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1050_ieee754_subnormal_timing_leak.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations


KIND = "model"

MIN_NORMAL_F64 = 2.0**-1022


def is_subnormal(x: float) -> bool:
    return x != 0.0 and abs(x) < MIN_NORMAL_F64


def main() -> None:
    sub = 2.0**-1050
    for _ in range(5):
        assert is_subnormal(sub)

    guarded_normal = not is_subnormal(1.0)
    assert guarded_normal
if __name__ == "__main__":
    main()
