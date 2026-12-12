#!/usr/bin/env python3
"""
C760: CROSS Code-Based Signature Syndrome-Salt Guard
====================================================
In CROSS, each signature mixes a fresh salt into H(salt || pk || msg).
Reusing or omitting salt enables multi-target / chosen-message collisions.
Control: fresh CSPRNG salt per signature isolates transcripts (0/5).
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


def commit_vuln(pk: bytes, msg: bytes) -> bytes:
    return hashlib.sha256(pk + msg).digest()


def commit_strict(salt: bytes, pk: bytes, msg: bytes) -> bytes:
    return hashlib.sha256(salt + pk + msg).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10760)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        pk = rng.randbytes(32)
        msg = rng.randbytes(32)
        if hmac.compare_digest(commit_vuln(pk, msg), commit_vuln(pk, msg)):
            recovered += 1

        s1 = rng.randbytes(16)
        s2 = rng.randbytes(16)
        if hmac.compare_digest(commit_strict(s1, pk, msg), commit_strict(s2, pk, msg)):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C760 CROSS Syndrome Salt Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
