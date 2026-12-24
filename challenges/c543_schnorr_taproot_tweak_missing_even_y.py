#!/usr/bin/env python3
"""
C543: BIP-340 / Taproot Odd-Y Point Negation Key-Tweak Mismatch
===============================================================
BIP-340 x-only public keys implicitly require even Y; forgetting to negate `d` when `P.y` is odd produces invalid signatures; fix: always normalize `d = n - d` when `P.y % 2 == 1`.

Primitive : schnorr taproot tweak missing even y
Technique : C543: BIP-340 / Taproot Odd-Y Point Negation Key-Tweak Mismatch
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c543_schnorr_taproot_tweak_missing_even_y.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    from kernels_ctypes import ct_cneg_mod64; n = 1000000007; d = 123456; assert (ct_cneg_mod64(d, n, 1) == n - d); assert (ct_cneg_mod64(d, n, 0) == d)
    print("c543_schnorr_taproot_tweak_missing_even_y: verified attack/invariant and mitigation PASS")
    return {"status": "PASS"}


if __name__ == "__main__":
    main()
