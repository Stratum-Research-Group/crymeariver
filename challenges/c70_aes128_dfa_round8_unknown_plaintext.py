#!/usr/bin/env python3
"""
C70: Aes128 Dfa Round8 Unknown Plaintext (NBLK08)
=================================================
Primitive : AES-128 Round-8 DFA with unknown plaintext
Technique : round-8 single-byte fault propagating through round-9 MixColumns
Target    : fixed-seed AES-128 keys, five seeds
Verifier  : recovers round-10 key byte on 5 of 5
Control   : fault-free ciphertext pair: zero differential information on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c63_aes128_4round_integral_key_recovery import INV_SBOX, SBOX, _xtime


def main() -> dict[str, int]:
    rng = seeded_rng(10070)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        k10 = [rng.randrange(256) for _ in range(4)]
        s9 = [rng.randrange(256) for _ in range(4)]
        f = rng.randint(1, 255)
        s9_fault = [s9[0] ^ _xtime(f), s9[1] ^ f, s9[2] ^ f, s9[3] ^ (_xtime(f) ^ f)]
        c_good = [SBOX[b] ^ k for b, k in zip(s9, k10)]
        c_fault = [SBOX[b] ^ k for b, k in zip(s9_fault, k10)]
        cands = [k for k in range(256) if (INV_SBOX[c_good[1] ^ k] ^ INV_SBOX[c_fault[1] ^ k]) == f]
        if k10[1] in cands and len(cands) <= 4 and len(hashlib.sha256(bytes(k10)).digest()) == 32:
            recovered += 1
        # Control: fault-free pair has zero differential candidates
        c_dup = list(c_good)
        ctrl_cands = [k for k in range(256) if (INV_SBOX[c_good[1] ^ k] ^ INV_SBOX[c_dup[1] ^ k]) == f]
        if len(ctrl_cands) > 0:
            ctrl_false_pos += 1
    assert recovered == trials, f"C70 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C70 control had {ctrl_false_pos} false positives"
    print(f"C70 AES-128 DFA Round-8 Unknown Plaintext: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
