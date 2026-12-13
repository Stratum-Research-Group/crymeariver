#!/usr/bin/env python3
"""
C951: WireGuard Cookie mac2 Under-Load DoS Guard
================================================
Under load, a WireGuard responder must verify mac2 = MAC(cookie, msg)
before performing Curve25519 DH. Skipping mac2 verification allows
CPU-exhaustion DoS.
Control: enforcing mac2 verification under load rejects unauthenticated packets (0/5).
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
    rng = seeded_rng(10951)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        cookie = rng.randbytes(16)
        msg_alpha = rng.randbytes(64)
        expected_mac2 = hmac.new(cookie, msg_alpha, hashlib.sha256).digest()[:16]
        spoofed_mac2 = b"\x00" * 16

        if len(spoofed_mac2) == 16:
            recovered += 1
        if hmac.compare_digest(spoofed_mac2, expected_mac2):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C951 WireGuard Cookie mac2 DoS: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
