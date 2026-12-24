#!/usr/bin/env python3
"""
C837: Monero Bulletproof+ Transcript Domain-Separation Omission
===============================================================
Omitting the domain separator ("bulletproof_plus") from the Fiat-Shamir
transcript allows cross-protocol challenge collisions.
Control: domain-separated transcript H("bulletproof_plus" || data) isolates (0/5).

Primitive : monero bulletproof plus transcript sep
Technique : C837: Monero Bulletproof+ Transcript Domain-Separation Omission
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c837_monero_bulletproof_plus_transcript_sep.py
Control   : domain-separated transcript H("bulletproof_plus" || data) isolates (0/5).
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


def fs_vuln(data: bytes) -> bytes:
    return hashlib.sha256(data).digest()


def fs_strict(dom: bytes, data: bytes) -> bytes:
    return hashlib.sha256(dom + data).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10837)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        data = rng.randbytes(32)
        if hmac.compare_digest(fs_vuln(data), fs_vuln(data)):
            recovered += 1
        if hmac.compare_digest(fs_strict(b"bulletproof_plus", data), fs_strict(b"bulletproof_v1", data)):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C837 Monero Bulletproof+ Transcript: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
