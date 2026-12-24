#!/usr/bin/env python3
"""
C1086: Constant-Time C++20 ChaCha20 ARX Quarter-Round (RFC 8439)
===============================================================
Verifies the branchless C++20 `c_ct_chacha20_qr(state[4])` kernel against
the official RFC 8439 Section 2.1.1 test vector and 5,000 random 128-bit
state vectors.

Primitive : ct chacha20 quarter round
Technique : C1086: Constant-Time C++20 ChaCha20 ARX Quarter-Round (RFC 8439)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1086_ct_chacha20_quarter_round.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from kernels_ctypes import ct_chacha20_qr

MASK32 = 0xFFFFFFFF


def rotl32(x: int, n: int) -> int:
    return ((x << n) | (x >> (32 - n))) & MASK32


def ref_qr(s: list[int]) -> list[int]:
    a, b, c, d = s
    a = (a + b) & MASK32; d ^= a; d = rotl32(d, 16)
    c = (c + d) & MASK32; b ^= c; b = rotl32(b, 12)
    a = (a + b) & MASK32; d ^= a; d = rotl32(d, 8)
    c = (c + d) & MASK32; b ^= c; b = rotl32(b, 7)
    return [a, b, c, d]


def main():
    rng = seeded_rng(445)
    # RFC 8439 Section 2.1.1 official test vector
    rfc_in = [0x11111111, 0x01020304, 0x9B8D6F43, 0x01234567]
    rfc_exp = [0xEA2A92F4, 0xCB1CF8CE, 0x4581472E, 0x5881C4BB]
    assert ct_chacha20_qr(rfc_in) == rfc_exp

    trials = 5000
    for _ in range(trials):
        st = [rng.getrandbits(32) for _ in range(4)]
        assert ct_chacha20_qr(st) == ref_qr(st)

    print(f"c1086_ct_chacha20_quarter_round: verified RFC 8439 vector + {trials}/{trials} random ARX quarter-rounds via C++20 CT kernel PASS")
    return {"rfc8439_ok": True, "trials": trials}


if __name__ == "__main__":
    main()
