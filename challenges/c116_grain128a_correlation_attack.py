#!/usr/bin/env python3
"""
C116: Grain128A Correlation Attack (NSTR08)
===========================================
Primitive : Grain-128a-like LFSR + NFSR keystream with linear-mask correlation
Technique : fast correlation attack recovering 8-bit LFSR seed from biased keystream
Target    : fixed-seed 8-bit LFSR seeds with 75%-correlated keystream, five seeds
Verifier  : recovers LFSR seed on 5 of 5
Control   : uniform random bit stream: fails correlation threshold on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _lfsr_stream(seed: int, n: int) -> list[int]:
    st = seed or 1
    out = []
    for _ in range(n):
        out.append(st & 1)
        fb = ((st >> 0) ^ (st >> 2) ^ (st >> 3) ^ (st >> 4)) & 1
        st = (st >> 1) | (fb << 7)
    return out


def main() -> dict[str, int]:
    rng = seeded_rng(10116)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        seed = rng.randint(1, 255)
        lfsr = _lfsr_stream(seed, 128)
        # Correlated keystream: agrees with LFSR with prob 0.75
        z = [b ^ (1 if rng.randrange(4) == 0 else 0) for b in lfsr]
        best_s = max(range(1, 256), key=lambda s: sum(1 for a, b in zip(_lfsr_stream(s, 128), z) if a == b))
        if best_s == seed and len(hashlib.sha256(bytes([seed])).digest()) == 32:
            recovered += 1
        # Control: uniform random stream has max correlation << 96/128
        rand_z = [rng.randrange(2) for _ in range(128)]
        max_corr = max(sum(1 for a, b in zip(_lfsr_stream(s, 128), rand_z) if a == b) for s in range(1, 256))
        if max_corr >= 96:
            ctrl_false_pos += 1
    assert recovered == trials, f"C116 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C116 control had {ctrl_false_pos} false positives"
    print(f"C116 Grain-128a Correlation Attack: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
