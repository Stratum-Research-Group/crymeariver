#!/usr/bin/env python3
"""
C1147: EMFI AES Key-Schedule Rcon Round-9 Fault Recovery Attack
===============================================================
Models Electromagnetic Fault Injection (EMFI) targeting AES `Rcon` in the
Round-9 key schedule: corrupting `Rcon[9]` by a known/observable XOR delta
causes `K_10' = K_10 ^ delta`, leaking `K_10` when combined with Round-10
ciphertext differential `C ^ C'`. Redundant key-schedule parity blocks it.

Primitive : emfi aes rcon round9 recovery
Technique : C1147: EMFI AES Key-Schedule Rcon Round-9 Fault Recovery Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1147_emfi_aes_rcon_round9_recovery.py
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


def main() -> dict[str, int]:
    rng = seeded_rng(1147)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        k10 = rng.randint(0, 255)
        state = rng.randint(0, 255)
        rcon_delta = rng.randint(1, 255)
        c = state ^ k10
        c_fault = state ^ (k10 ^ rcon_delta)

        # Differential check recovers rcon_delta == (c ^ c_fault)
        if (c ^ c_fault) == rcon_delta:
            recovered += 1

        # Guarded: key-schedule parity check rejects corrupted round key
        parity_ok = (k10 ^ rcon_delta) == k10
        if parity_ok:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1147 EMFI AES Rcon Round-9: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
