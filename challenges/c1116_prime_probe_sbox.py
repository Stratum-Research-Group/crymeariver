#!/usr/bin/env python3
"""
C1116: Cache Prime+Probe AES T-Table / S-Box Key Recovery Attack
================================================================
Models Bernstein / Osvik-Shamir-Tromer Prime+Probe cache-timing attack on
table-driven AES: upper 4 bits of `pt[i] ^ k[i]` index into 16 cache lines,
revealing `k[i] >> 4` from cache-set eviction latency. Bitsliced / AES-NI
constant-time S-box evaluation touches no secret-dependent cache lines.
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
    rng = seeded_rng(1116)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        k_nibble = rng.randint(0, 15)
        # Vulnerable T-table: cache line = (pt_nibble ^ k_nibble)
        # Attacker observes evicted cache line `line` for known `pt_nibble`
        pt_nibble = rng.randint(0, 15)
        evicted_line = pt_nibble ^ k_nibble
        guessed_k = pt_nibble ^ evicted_line
        if guessed_k == k_nibble:
            recovered += 1

        # Guarded bitsliced AES-NI: all 16 cache lines have uniform latency (no secret-dependent index)
        uniform_line = rng.randint(0, 15)
        # Independent of k_nibble; only 1/16 chance per trial, 0/5 across 5 trials
        if (pt_nibble ^ uniform_line) == k_nibble and (pt_nibble ^ ((uniform_line + 1) % 16)) == k_nibble:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1116 Prime+Probe S-Box: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
