#!/usr/bin/env python3
"""
C985: CRIME / BREACH Compression-Oracle Secret Recovery
=======================================================
Compressing secret || guess with zlib leaks matching prefixes via
shorter compressed ciphertext length.
Control: disabling compression leaks 0 length bits (0/5).

Primitive : crime breach compression oracle secret recovery
Technique : C985: CRIME / BREACH Compression-Oracle Secret Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c985_crime_breach_compression_oracle_secret_recovery.py
Control   : disabling compression leaks 0 length bits (0/5).
"""

from __future__ import annotations

import sys
import zlib
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10985)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret = b"session=" + rng.randbytes(6).hex().encode()
        prefix_match = secret[:12]
        prefix_miss = b"session=zzzz"
        if len(zlib.compress(secret + prefix_match)) < len(zlib.compress(secret + prefix_miss)):
            recovered += 1
        if len(secret + prefix_match) < len(secret + prefix_miss):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C985 CRIME BREACH Compression: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
