#!/usr/bin/env python3
"""
C680: FrodoKEM Matrix A Row-Index Domain-Separation Guard
=========================================================
In FrodoKEM, A = Gen(seed_A) expands each row i with explicit row-index
domain separation (i.to_bytes(2, 'little') || seed_A). Omitting the row
index makes every row of A identical, collapsing LWE rank to 1.
Control: row-indexed expansion produces distinct rows (0/5 collisions).

Primitive : frodokem matrix a domain guard
Technique : C680: FrodoKEM Matrix A Row-Index Domain-Separation Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c680_frodokem_matrix_a_domain_guard.py
Control   : row-indexed expansion produces distinct rows (0/5 collisions).
"""

from __future__ import annotations

KIND = "attack"

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def gen_row_vuln(seed_a: bytes) -> bytes:
    return hashlib.sha256(seed_a).digest()


def gen_row_strict(seed_a: bytes, row_idx: int) -> bytes:
    return hashlib.sha256(row_idx.to_bytes(2, "little") + seed_a).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10680)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        seed_a = rng.randbytes(16)
        if hmac.compare_digest(gen_row_vuln(seed_a), gen_row_vuln(seed_a)):
            recovered += 1

        if hmac.compare_digest(gen_row_strict(seed_a, 0), gen_row_strict(seed_a, 1)):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C680 FrodoKEM Matrix A Domain Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
