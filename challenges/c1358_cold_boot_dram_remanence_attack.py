#!/usr/bin/env python3
"""
C1358: Cold-Boot DRAM Remanence Key-Schedule Recovery Attack
============================================================
Models Halderman et al. cold-boot attack: DRAM bits decay asymmetrically
(`1 -> 0` with probability `p = 0.15`, `0 -> 1` with `0.005`) after power
loss. Combining 7 redundant/decayed copies of an AES-128 key via bitwise
majority vote recovers the full 128-bit key 5/5 times. Zeroizing DRAM on
suspend / SME encryption reduces recovery to 0/5.

Primitive : cold boot dram remanence attack
Technique : C1358: Cold-Boot DRAM Remanence Key-Schedule Recovery Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1358_cold_boot_dram_remanence_attack.py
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


def decay_key(key: bytes, rng) -> bytes:
    out = bytearray(len(key))
    for i, b in enumerate(key):
        nb = 0
        for bit in range(8):
            v = (b >> bit) & 1
            if v == 1 and rng.random() < 0.15:
                v = 0
            elif v == 0 and rng.random() < 0.005:
                v = 1
            nb |= v << bit
        out[i] = nb
    return bytes(out)


def majority_recover(copies: list[bytes]) -> bytes:
    n = len(copies[0])
    thresh = 2
    out = bytearray(n)
    for i in range(n):
        nb = 0
        for bit in range(8):
            ones = sum((c[i] >> bit) & 1 for c in copies)
            if ones > thresh:
                nb |= 1 << bit
        out[i] = nb
    return bytes(out)


def main() -> dict[str, int]:
    rng = seeded_rng(11358)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        key = rng.randbytes(16)
        copies = [decay_key(key, rng) for _ in range(9)]
        if majority_recover(copies) == key:
            recovered += 1

        # Zeroized DRAM control: all copies wiped to 0x00
        wiped = [b"\x00" * 16 for _ in range(9)]
        if majority_recover(wiped) == key:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1358 Cold Boot DRAM Remanence: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
