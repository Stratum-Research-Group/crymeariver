#!/usr/bin/env python3
"""
C799: zkVM Unaligned Memory-Access Constraint Omission
======================================================
In a RISC-V / zkVM circuit, omitting the 4-byte alignment check
(addr % 4 == 0) on word loads/stores lets a malicious prover read/write
unaligned overlapping memory words.
Control: enforcing addr % 4 == 0 rejects unaligned accesses (0/5).

Primitive : zkvm memory alignment
Technique : C799: zkVM Unaligned Memory-Access Constraint Omission
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c799_zkvm_memory_alignment.py
Control   : enforcing addr % 4 == 0 rejects unaligned accesses (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def mem_access_vuln(addr: int) -> bool:
    return addr >= 0


def mem_access_strict(addr: int) -> bool:
    return addr >= 0 and (addr % 4) == 0


def main() -> dict[str, int]:
    rng = seeded_rng(10799)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        unaligned_addr = rng.randrange(1, 1000) * 4 + rng.choice([1, 2, 3])
        if mem_access_vuln(unaligned_addr):
            recovered += 1
        if mem_access_strict(unaligned_addr):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C799 zkVM Memory Alignment: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
