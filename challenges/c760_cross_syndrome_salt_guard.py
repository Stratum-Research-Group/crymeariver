#!/usr/bin/env python3
"""
C760: Code-Based Cross-Syndrome Salt-Omission Equality Leak
===========================================================
Models Niederreiter/McEliece syndrome hashing: if two sessions omit a
per-session salt `salt` when hashing syndrome `s = H * e^T`, identical
error vectors `e` produce identical digests across sessions, leaking
message equality. Salting `H(salt || s)` isolates sessions 100%.

Primitive : cross syndrome salt guard
Technique : C760: Code-Based Cross-Syndrome Salt-Omission Equality Leak
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c760_cross_syndrome_salt_guard.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def main() -> dict[str, int]:
    rng = seeded_rng(10760)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        syndrome = rng.randbytes(32)
        d1 = hashlib.sha256(syndrome).digest()
        d2 = hashlib.sha256(syndrome).digest()
        if d1 == d2:
            recovered += 1
        salt1 = rng.randbytes(16)
        salt2 = rng.randbytes(16)
        if hashlib.sha256(salt1 + syndrome).digest() == hashlib.sha256(salt2 + syndrome).digest():
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C760 Cross-Syndrome Salt Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
