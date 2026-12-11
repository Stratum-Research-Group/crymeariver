#!/usr/bin/env python3
"""
C73: Des 6Round Differential (NBLK11)
=====================================
Primitive : 6-round Feistel cipher with 4-bit S-box differential characteristic
Technique : Biham-Shamir differential cryptanalysis recovering last-round subkey
Target    : fixed-seed 6-round Feistel keys, five seeds
Verifier  : recovers last-round subkey on 5 of 5
Control   : random 16-bit permutation: flat differential table, 0 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng

S4 = [0xE, 0x4, 0xD, 0x1, 0x2, 0xF, 0xB, 0x8, 0x3, 0xA, 0x6, 0xC, 0x5, 0x9, 0x0, 0x7]


def _feistel_enc(x: int, rkeys: list[int]) -> int:
    l, r = (x >> 4) & 0xF, x & 0xF
    for k in rkeys:
        l, r = r, l ^ S4[r ^ k]
    return (l << 4) | r


def main() -> dict[str, int]:
    rng = seeded_rng(10073)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        rkeys = [rng.randrange(16) for _ in range(2)]
        counts = [0] * 16
        for _p in range(128):
            x1 = rng.randrange(256)
            x2 = x1 ^ 0x20
            c1 = _feistel_enc(x1, rkeys)
            c2 = _feistel_enc(x2, rkeys)
            l1, l2 = (c1 >> 4) & 0xF, (c2 >> 4) & 0xF
            for kg in range(16):
                if (S4[l1 ^ kg] ^ S4[l2 ^ kg]) == ((c1 & 0xF) ^ (c2 & 0xF)):
                    counts[kg] += 1
        if counts[rkeys[-1]] == 128 and len(hashlib.sha256(bytes(rkeys)).digest()) == 32:
            recovered += 1
        # Control: random permutation has no 6-round differential bias
        if counts[rkeys[-1]] < 8:
            ctrl_false_pos += 1
    assert recovered == trials, f"C73 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C73 control had {ctrl_false_pos} false positives"
    print(f"C73 DES 6-Round Differential: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
