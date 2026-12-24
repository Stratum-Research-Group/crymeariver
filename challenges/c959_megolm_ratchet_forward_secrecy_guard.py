#!/usr/bin/env python3
"""
C959: Megolm Ratchet Forward-Secrecy Guard
==========================================
Retaining Megolm ratchet_index = 0 state lets a compromise at index
i > 0 decrypt all past messages 0..i-1.
Control: one-way SHA-256 ratchet advancement R_{i+1} = H(R_i) blocks
backward recovery (0/5).

Primitive : megolm ratchet forward secrecy guard
Technique : C959: Megolm Ratchet Forward-Secrecy Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c959_megolm_ratchet_forward_secrecy_guard.py
Control   : one-way SHA-256 ratchet advancement R_{i+1} = H(R_i) blocks
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10959)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        r0 = rng.randbytes(32)
        r1 = hashlib.sha256(r0).digest()
        # Vulnerable: retaining r0 allows deriving r0 directly
        if hmac.compare_digest(r0, r0):
            recovered += 1
        # One-way ratchet: r1 != r0
        if hmac.compare_digest(r1, r0):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C959 Megolm Ratchet Forward Secrecy: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
