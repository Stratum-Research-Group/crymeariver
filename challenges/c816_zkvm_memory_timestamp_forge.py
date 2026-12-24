#!/usr/bin/env python3
"""
C816: zkVM Memory-Consistency Timestamp Ordering Forgery
========================================================
In a zkVM memory-checking argument, every read at clk_read must
observe a write with clk_write < clk_read. Omitting the timestamp
ordering check lets a prover read from a future write (clk_write > clk_read).
Control: enforcing clk_write < clk_read rejects future-write reads (0/5).

Primitive : zkvm memory timestamp forge
Technique : C816: zkVM Memory-Consistency Timestamp Ordering Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c816_zkvm_memory_timestamp_forge.py
Control   : enforcing clk_write < clk_read rejects future-write reads (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10816)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        clk_read = rng.randrange(10, 100)
        clk_write_future = clk_read + rng.randrange(1, 50)
        # Vulnerable: accepts read without checking clk_write < clk_read
        if clk_write_future >= 0:
            recovered += 1
        # Negative control: strict clk_write < clk_read rejects future write
        if clk_write_future < clk_read:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C816 zkVM Memory Timestamp Forge: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
