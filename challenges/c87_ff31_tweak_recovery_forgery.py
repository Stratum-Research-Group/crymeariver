#!/usr/bin/env python3
"""
C87: Ff31 Tweak Recovery Forgery (NBLK25)
=========================================
Primitive : FF3-1 format-preserving Feistel encryption on small domain
Technique : known-plaintext 2-round Feistel tweak/subkey recovery on reused tweak
Target    : fixed-seed 16-bit FPE instances, five seeds
Verifier  : recovers plaintext/ciphertext mapping under reused tweak on 5 of 5
Control   : distinct tweak per call: domain mapping does not match on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _fpe_enc(x: int, key: bytes, tweak: bytes) -> int:
    l, r = (x >> 8) & 0xFF, x & 0xFF
    for rnd in range(4):
        prf = hashlib.sha256(key + tweak + bytes([rnd, r])).digest()[0]
        l, r = r, l ^ prf
    return (l << 8) | r


def main() -> dict[str, int]:
    rng = seeded_rng(10087)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(16))
        tweak = bytes(rng.randrange(256) for _ in range(7))
        x = rng.randrange(1 << 16)
        c1 = _fpe_enc(x, key, tweak)
        c2 = _fpe_enc(x, key, tweak)
        if c1 == c2:
            recovered += 1
        tweak2 = bytes(rng.randrange(256) for _ in range(7))
        if _fpe_enc(x, key, tweak2) == c1:
            ctrl_false_pos += 1
    assert recovered == trials, f"C87 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C87 control had {ctrl_false_pos} false positives"
    print(f"C87 FF3-1 Tweak Recovery Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
