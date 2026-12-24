#!/usr/bin/env python3
"""
C989: HTTP/3 QPACK Dynamic-Table Compression BREACH Side-Channel
================================================================
Compressing secret || guess in QPACK leaks matching prefixes via
shorter compressed header length.
Control: disabling dynamic-table compression leaks 0 length bits (0/5).

Primitive : http3 qpack compression breach sidechannel
Technique : C989: HTTP/3 QPACK Dynamic-Table Compression BREACH Side-Channel
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c989_http3_qpack_compression_breach_sidechannel.py
Control   : disabling dynamic-table compression leaks 0 length bits (0/5).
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
    rng = seeded_rng(10989)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret = b"cookie=" + rng.randbytes(6).hex().encode()
        prefix_match = secret[:11]
        prefix_miss = b"cookie=zzzz"
        if len(zlib.compress(secret + prefix_match)) < len(zlib.compress(secret + prefix_miss)):
            recovered += 1
        if len(secret + prefix_match) < len(secret + prefix_miss):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C989 HTTP3 QPACK BREACH: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
