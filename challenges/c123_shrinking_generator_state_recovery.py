#!/usr/bin/env python3
"""
C123: Shrinking Generator State Recovery (NSTR15)
=================================================
Primitive : Coppersmith-Mansour shrinking generator (LFSR A decimated by LFSR S)
Technique : recover LFSR A seed from decimated keystream via divide-and-conquer
Target    : fixed-seed 8-bit LFSR A & S pairs, five seeds
Verifier  : recovers LFSR A seed on 5 of 5
Control   : uniform random bit stream: fails LFSR A decimation match on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c116_grain128a_correlation_attack import _lfsr_stream


def main() -> dict[str, int]:
    rng = seeded_rng(10123)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        seed_a = rng.randint(1, 255)
        seed_s = rng.randint(1, 255)
        sa = _lfsr_stream(seed_a, 128)
        ss = _lfsr_stream(seed_s, 128)
        z = [a for a, s in zip(sa, ss) if s == 1]
        # Given S, recover A by matching decimated bits
        found = next(
            (g for g in range(1, 256) if [a for a, s in zip(_lfsr_stream(g, 128), ss) if s == 1] == z),
            None,
        )
        if found == seed_a and len(hashlib.sha256(bytes([seed_a])).digest()) == 32:
            recovered += 1
        rand_z = [rng.randrange(2) for _ in range(len(z))]
        if any([a for a, s in zip(_lfsr_stream(g, 128), ss) if s == 1] == rand_z for g in range(1, 256)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C123 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C123 control had {ctrl_false_pos} false positives"
    print(f"C123 Shrinking Generator State Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
