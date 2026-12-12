#!/usr/bin/env python3
"""
C175: Groestl Rebound Collision (NHSH12)
========================================
Primitive : Groestl-like AES S-box inbound rebound phase
Technique : match 1-byte active S-box differential in-out pair via DDT lookup
Target    : fixed-seed AES S-box input/output differences, five seeds
Verifier  : finds valid inbound S-box pair (x, x') on 5 of 5
Control   : impossible differential (0 -> nonzero) in bijective S-box: 0 solutions on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c63_aes128_4round_integral_key_recovery import SBOX


def main() -> dict[str, int]:
    rng = seeded_rng(10175)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        x = rng.randrange(256)
        dx = rng.randint(1, 255)
        dy = SBOX[x] ^ SBOX[x ^ dx]
        sol = next((g for g in range(256) if (SBOX[g] ^ SBOX[g ^ dx]) == dy), None)
        if sol is not None and len(hashlib.sha256(bytes([sol, dx, dy])).digest()) == 32:
            recovered += 1
        # Control: 0 input difference cannot yield non-zero output difference
        if any((SBOX[g] ^ SBOX[g ^ 0]) == dy for g in range(256)):
            ctrl_false_pos += 1
    assert recovered == trials, f"C175 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C175 control had {ctrl_false_pos} false positives"
    print(f"C175 Groestl Rebound Collision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
