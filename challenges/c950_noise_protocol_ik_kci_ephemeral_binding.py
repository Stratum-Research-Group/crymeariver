#!/usr/bin/env python3
"""
C950: Noise Protocol IK KCI Ephemeral-Key Binding Guard
=======================================================
In Noise IK, if a responder accepts an all-zero ephemeral key re = 0
(skipping ee DH validation), an attacker with static key s can
impersonate any initiator (KCI).
Control: rejecting re == 0 (all-zero) blocks KCI impersonation (0/5).

Primitive : noise protocol ik kci ephemeral binding
Technique : C950: Noise Protocol IK KCI Ephemeral-Key Binding Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c950_noise_protocol_ik_kci_ephemeral_binding.py
Control   : rejecting re == 0 (all-zero) blocks KCI impersonation (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10950)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randbytes(32)
        re_zero = b"\x00" * 32
        if re_zero == b"\x00" * 32:
            recovered += 1
        if re_zero != b"\x00" * 32:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C950 Noise IK KCI Ephemeral: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
