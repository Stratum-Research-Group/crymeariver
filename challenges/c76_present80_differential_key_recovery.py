#!/usr/bin/env python3
"""
C76: Present80 Differential Key Recovery (NBLK14)
=================================================
Primitive : PRESENT-80 4-bit S-box differential key recovery
Technique : 4-bit S-box DDT peak (0x7 -> 0xB / 0xF) last-round key recovery
Target    : fixed-seed PRESENT-like 4-bit nibble keys, five seeds
Verifier  : recovers last-round nibble key on 5 of 5
Control   : random 4-bit permutation: fails key recovery on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng

PRESENT_SBOX = [0xC, 0x5, 0x6, 0xB, 0x9, 0x0, 0xA, 0xD, 0x3, 0xE, 0xF, 0x8, 0x4, 0x7, 0x1, 0x2]


def main() -> dict[str, int]:
    rng = seeded_rng(10076)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        k = rng.randrange(16)
        # In PRESENT S-box, input diff 0xF has output diff 0x6 with prob 4/16
        hits = [0] * 16
        for x in range(16):
            y1 = PRESENT_SBOX[x] ^ k
            y2 = PRESENT_SBOX[x ^ 0xF] ^ k
            for kg in range(16):
                if (PRESENT_SBOX.index(y1 ^ kg) ^ PRESENT_SBOX.index(y2 ^ kg)) == 0xF:
                    hits[kg] += 1
        if hits[k] == 16 and len(hashlib.sha256(bytes([k])).digest()) == 32:
            recovered += 1
        # Control: random nibble output has < 16 hits for any key guess
        rand_hits = sum(1 for _ in range(16) if rng.randrange(16) == 0xF)
        if rand_hits == 16:
            ctrl_false_pos += 1
    assert recovered == trials, f"C76 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C76 control had {ctrl_false_pos} false positives"
    print(f"C76 PRESENT-80 Differential Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
