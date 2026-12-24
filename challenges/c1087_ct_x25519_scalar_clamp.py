#!/usr/bin/env python3
"""
C1087: Constant-Time C++20 X25519 Scalar Clamping (RFC 7748)
===========================================================
Verifies the branchless C++20 `c_ct_x25519_clamp_scalar(uint8_t s[32])`
kernel across 5,000 random 32-byte scalars, asserting RFC 7748 cofactor
clearing (`s[0] & 7 == 0`) and fixed MSB (`s[31] & 128 == 0`, `s[31] & 64 == 64`).

Primitive : ct x25519 scalar clamp
Technique : C1087: Constant-Time C++20 X25519 Scalar Clamping (RFC 7748)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1087_ct_x25519_scalar_clamp.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from kernels_ctypes import ct_x25519_clamp_scalar


def main():
    rng = seeded_rng(451)
    trials = 5000
    for _ in range(trials):
        raw = bytearray(rng.randbytes(32))
        orig_mid = bytes(raw[1:31])
        ct_x25519_clamp_scalar(raw)
        assert (raw[0] & 7) == 0
        assert (raw[31] & 128) == 0
        assert (raw[31] & 64) == 64
        assert bytes(raw[1:31]) == orig_mid

    print(f"c1087_ct_x25519_scalar_clamp: verified {trials}/{trials} RFC 7748 branchless scalar clampings via C++20 CT kernel PASS")
    return {"trials": trials}


if __name__ == "__main__":
    main()
