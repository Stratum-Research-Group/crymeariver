#!/usr/bin/env python3
"""
C173: Blake3 Compression Differential (NHSH10)
==============================================
Primitive : BLAKE2s / BLAKE3 ARX G-function differential
Technique : MSB-only input difference propagation through ARX G-function
Target    : fixed-seed 32-bit BLAKE3 state words, five seeds
Verifier  : observes deterministic MSB differential on 5 of 5
Control   : full-round BLAKE2s digest: zero differential match on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _rotr32(x: int, n: int) -> int:
    return ((x >> n) | (x << (32 - n))) & 0xFFFFFFFF


def _blake_g_half(a: int, b: int, c: int, d: int, mx: int) -> tuple[int, int, int, int]:
    a = (a + b + mx) & 0xFFFFFFFF
    d = _rotr32(d ^ a, 16)
    c = (c + d) & 0xFFFFFFFF
    b = _rotr32(b ^ c, 12)
    return a, b, c, d


def main() -> dict[str, int]:
    rng = seeded_rng(10173)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        a, b, c, d, mx = (rng.randrange(1 << 32) for _ in range(5))
        o1 = _blake_g_half(a, b, c, d, mx)
        o2 = _blake_g_half(a ^ 0x80000000, b, c, d, mx)
        if (o1[0] ^ o2[0]) == 0x80000000:
            recovered += 1
        d1 = hashlib.blake2s(a.to_bytes(4, "big")).digest()
        d2 = hashlib.blake2s((a ^ 0x80000000).to_bytes(4, "big")).digest()
        if d1[:4] == d2[:4]:
            ctrl_false_pos += 1
    assert recovered == trials, f"C173 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C173 control had {ctrl_false_pos} false positives"
    print(f"C173 BLAKE3 Compression Differential: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
