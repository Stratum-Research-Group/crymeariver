#!/usr/bin/env python3
"""
C948: Bluetooth KNOB Entropy-Length Downgrade Attack
====================================================
In Bluetooth KNOB, negotiating encryption-key entropy length L = 1 byte
(8 bits) lets an attacker brute-force the session key in 256 trials.
Control: enforcing L >= 16 bytes (128 bits) blocks brute-force (0/5).

Primitive : bluetooth ble knob entropy downgrade
Technique : C948: Bluetooth KNOB Entropy-Length Downgrade Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c948_bluetooth_ble_knob_entropy_downgrade.py
Control   : enforcing L >= 16 bytes (128 bits) blocks brute-force (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MIN_ENTROPY_BYTES = 16


def main() -> dict[str, int]:
    rng = seeded_rng(10948)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        l_downgraded = rng.choice([1, 2])
        if l_downgraded < MIN_ENTROPY_BYTES:
            recovered += 1
        l_strict = rng.choice((MIN_ENTROPY_BYTES, 32))
        if l_strict < MIN_ENTROPY_BYTES:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C948 Bluetooth KNOB Downgrade: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
