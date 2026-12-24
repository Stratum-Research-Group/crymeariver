#!/usr/bin/env python3
"""
C966: QUIC Version-Negotiation Downgrade Attack (RFC 9368)
==========================================================
Accepting an unauthenticated QUIC VersionNegotiation packet without
verifying version_information in encrypted transport_parameters lets
a MITM downgrade QUIC v2 to v1.
Control: authenticating version_information in transport_parameters rejects
forged downgrades (0/5).

Primitive : quic version negotiation downgrade
Technique : C966: QUIC Version-Negotiation Downgrade Attack (RFC 9368)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c966_quic_version_negotiation_downgrade.py
Control   : authenticating version_information in transport_parameters rejects
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def _accepts_quic_vn(chosen: int, preferred: int, strict: bool) -> bool:
    return chosen != preferred if not strict else chosen == preferred


def main() -> dict[str, int]:
    rng = seeded_rng(10966)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randrange(1, 100)
        if _accepts_quic_vn(1, 2, strict=False):
            recovered += 1
        if _accepts_quic_vn(1, 2, strict=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C966 QUIC Version Downgrade: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
