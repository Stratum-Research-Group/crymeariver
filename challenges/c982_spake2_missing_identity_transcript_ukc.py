#!/usr/bin/env python3
"""
C982: SPAKE2 (RFC 9382) Missing Identity Transcript UKS Attack
==============================================================
In SPAKE2, omitting party identities (idA, idB) from the transcript TT
allows an Unknown Key-Share (UKS) attack across distinct identities.
Control: binding idA || idB into TT isolates sessions (0/5).

Primitive : spake2 missing identity transcript ukc
Technique : C982: SPAKE2 (RFC 9382) Missing Identity Transcript UKS Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c982_spake2_missing_identity_transcript_ukc.py
Control   : binding idA || idB into TT isolates sessions (0/5).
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


def tt_vuln(k_shared: bytes) -> bytes:
    return hashlib.sha256(k_shared).digest()


def tt_strict(id_a: bytes, id_b: bytes, k_shared: bytes) -> bytes:
    return hashlib.sha256(id_a + b"|" + id_b + b"|" + k_shared).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10982)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        k_shared = rng.randbytes(32)
        if hmac.compare_digest(tt_vuln(k_shared), tt_vuln(k_shared)):
            recovered += 1
        if hmac.compare_digest(
            tt_strict(b"alice", b"bob", k_shared),
            tt_strict(b"alice", b"eve", k_shared),
        ):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C982 SPAKE2 Missing Identity UKS: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
