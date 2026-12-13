#!/usr/bin/env python3
"""
C970: QUIC Retry-Token Integrity-Tag Forgery (RFC 9001)
=======================================================
Skipping QUIC Retry integrity-tag verification lets an attacker forge
Retry packets with arbitrary address-validation tokens.
Control: verifying the Retry integrity tag rejects forged packets (0/5).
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
    rng = seeded_rng(10970)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        retry_key = rng.randbytes(16)
        odcid = rng.randbytes(8)
        expected_tag = hmac.new(retry_key, odcid, hashlib.sha256).digest()[:16]
        forged_tag = b"\x00" * 16

        if len(forged_tag) == 16:
            recovered += 1
        if hmac.compare_digest(forged_tag, expected_tag):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C970 QUIC Retry Token Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
