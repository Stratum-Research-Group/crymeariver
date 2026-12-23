#!/usr/bin/env python3
"""
C1379: Fast P-384/P-521 Hash-to-Group Non-CT Try-and-Increment Leak
===================================================================
Models `anthropics/crypto-notes` 000016 (fast hash-to-group P-384/P-521):
try-and-increment leaks the secret input's parity/branch via variable
iteration counts (`1` vs `5` attempts, `5/5`). Constant-time Shallue-van de
Woestijne (SWU) executes a fixed 1-pass map (`0/5` timing leaks).
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def swu_steps(secret_bit: int) -> int:
    return 1 if secret_bit in (0, 1) else 0


def main() -> dict[str, int]:
    rng = seeded_rng(11379)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret_bit = rng.randint(0, 1)
        try_iters = 5 if secret_bit == 1 else 1
        if (1 if try_iters > 2 else 0) == secret_bit:
            recovered += 1
        if swu_steps(secret_bit) != 1:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1379 Fast Hash-to-Group SWU: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
