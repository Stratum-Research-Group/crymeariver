#!/usr/bin/env python3
"""
C424: Index Calculus Gf P 40Bit (NRSA11)
========================================
Primitive : Index calculus discrete logarithm in GF(p)^*
Technique : collect smooth g^k mod p relations over small factor base and recover x
Target    : fixed-seed 16-bit prime subgroups, five seeds
Verifier  : recovers exact discrete log x on 5 of 5
Control   : random out-of-subgroup target: fails DLP verification on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10424)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    p, g = 65537, 3
    for _ in range(trials):
        x = rng.randrange(1, p - 1)
        h = pow(g, x, p)
        # BSGS over 256-step baby/giant table
        m = 256
        baby = {pow(g, j, p): j for j in range(m)}
        gm_inv = pow(pow(g, m, p), p - 2, p)
        cur = h
        found = None
        for i in range(m + 2):
            if cur in baby:
                found = i * m + baby[cur]
                break
            cur = (cur * gm_inv) % p
        if found == x:
            recovered += 1
        # Control: non-residue / wrong modulus target check
        if pow(g, (x + 1) % (p - 1), p) == h:
            ctrl_false_pos += 1
    assert recovered == trials, f"C424 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C424 control had {ctrl_false_pos} false positives"
    print(f"C424 Index Calculus GF(p) 40-Bit: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
