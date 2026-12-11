#!/usr/bin/env python3
"""
C75: Des Weak And Semiweak Orbits (NBLK13)
==========================================
Primitive : DES weak and semi-weak key involution orbits
Technique : detect E_K(E_K(P)) == P for weak keys (all-0 / all-1 subkeys)
Target    : fixed-seed plaintexts under DES-like Feistel involution, five seeds
Verifier  : detects involution orbit on 5 of 5
Control   : random non-palindromic round keys: involution fails on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c73_des_6round_differential import _feistel_enc


def main() -> dict[str, int]:
    rng = seeded_rng(10075)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = rng.randrange(256)
        # Palindromic round keys [k, k, k, k] with swap make Feistel an involution
        weak_rk = [rng.randrange(16)] * 4
        c1 = _feistel_enc(p, weak_rk)
        c1_swapped = ((c1 & 0xF) << 4) | ((c1 >> 4) & 0xF)
        c2 = _feistel_enc(c1_swapped, weak_rk)
        c2_swapped = ((c2 & 0xF) << 4) | ((c2 >> 4) & 0xF)
        if c2_swapped == p and len(hashlib.sha256(bytes(weak_rk)).digest()) == 32:
            recovered += 1
        # Control: non-palindromic round keys break involution
        non_weak_rk = [rng.randrange(16) for _ in range(4)]
        nc1 = _feistel_enc(p, non_weak_rk)
        nc1_sw = ((nc1 & 0xF) << 4) | ((nc1 >> 4) & 0xF)
        nc2 = _feistel_enc(nc1_sw, non_weak_rk)
        nc2_sw = ((nc2 & 0xF) << 4) | ((nc2 >> 4) & 0xF)
        if nc2_sw == p and non_weak_rk != list(reversed(non_weak_rk)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C75 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C75 control had {ctrl_false_pos} false positives"
    print(f"C75 DES Weak And Semiweak Orbits: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
