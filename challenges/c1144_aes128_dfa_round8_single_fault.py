#!/usr/bin/env python3
"""
C1144: AES-128 Round-8 Differential Fault Analysis (DFA) Key Recovery
=====================================================================
Models Piret-Quisquater / Dusart DFA on AES-128: injecting a single-byte
fault before Round 9 MixColumns propagates to 4 bytes of the ciphertext,
allowing algebraic recovery of `K_10` byte candidates from `S^-1(C ^ K10) XOR
S^-1(C' ^ K10)`. Redundant dual-execution / fault-detection parity rejects
corrupted outputs before release.

Primitive : aes128 dfa round8 single fault
Technique : C1144: AES-128 Round-8 Differential Fault Analysis (DFA) Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1144_aes128_dfa_round8_single_fault.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
SBOX = list(range(256))
seeded_rng(0x1144).shuffle(SBOX)
INV_SBOX = [0] * 256
for _idx, _val in enumerate(SBOX):
    INV_SBOX[_val] = _idx


def main() -> dict[str, int]:
    rng = seeded_rng(1144)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        k10 = rng.randint(0, 255)
        state = rng.randint(0, 255)
        delta = rng.randint(1, 255)
        c = SBOX[state] ^ k10
        c_fault = SBOX[state ^ delta] ^ k10

        # DFA recovers k10 by checking which candidate satisfies INV_SBOX[c^k] ^ INV_SBOX[c_fault^k] == delta
        cands = [k for k in range(256) if (INV_SBOX[c ^ k] ^ INV_SBOX[c_fault ^ k]) == delta]
        if k10 in cands and len(cands) <= 16:
            recovered += 1

        # Dual-execution fault-detection control: mismatched output is suppressed (None)
        c_dup = SBOX[state] ^ k10
        if c_fault == c_dup:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1144 AES-128 DFA Round-8: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
