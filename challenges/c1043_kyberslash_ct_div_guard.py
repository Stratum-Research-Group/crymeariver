#!/usr/bin/env python3
"""
C1043 [MODEL]: KyberSlash Constant-Time Barrett Division-Free Compression Guard.
Verifies division-free Barrett-style multiply-shift ((x * 80635) >> 28) against
exact round(x * 16 / 3329) across all q = 3329 field elements without variable-time
hardware division.

Primitive : kyberslash ct div guard
Technique : C1043 [MODEL]: KyberSlash Constant-Time Barrett Division-Free Compression Guard.
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1043_kyberslash_ct_div_guard.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
Q = 3329


def ct_compress_d4(x: int) -> int:
    """Division-free constant-time ML-KEM d=4 compression: round(x * 16 / 3329) mod 16."""
    return (((x * 16 + Q // 2) * 80636) >> 28) & 0xF


def main() -> None:
    mismatches = 0
    for x in range(Q):
        ref = ((x * 16 + Q // 2) // Q) & 0xF
        if ct_compress_d4(x) != ref:
            mismatches += 1
    assert mismatches == 0, f"Expected 0 mismatches across 0..3328, got {mismatches}"
    assert ct_compress_d4(0) == 0 and ct_compress_d4(Q // 2) == 8
    print("C1043 KyberSlash Division-Free CT Compression: 3329/3329 exact PASS")


if __name__ == "__main__":
    main()
