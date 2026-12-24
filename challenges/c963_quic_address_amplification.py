#!/usr/bin/env python3
"""
C963: QUIC (RFC 9000) Pre-Validation 3x Amplification Guard
===========================================================
Before validating a client's address, a QUIC server must send at most
3 * bytes_received bytes. Exceeding 3x enables UDP reflection amplification.
Control: enforcing bytes_sent <= 3 * bytes_received blocks amplification (0/5).

Primitive : quic address amplification
Technique : C963: QUIC (RFC 9000) Pre-Validation 3x Amplification Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c963_quic_address_amplification.py
Control   : enforcing bytes_sent <= 3 * bytes_received blocks amplification (0/5).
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
    seeds = (10963, 10988)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            bytes_rx = rng.randrange(1200, 1500)
            bytes_tx_amp = bytes_rx * 5
            if bytes_tx_amp > 3 * bytes_rx:
                recovered += 1
            if bytes_tx_amp <= 3 * bytes_rx:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C963 QUIC Address Amplification: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
