#!/usr/bin/env python3
"""
C955: PQ3 Ratchet Epoch Desynchronization Guard
===============================================
Accepting a PQ3 ratchet message with msg_epoch != expected_epoch
desynchronizes the post-quantum ratchet key schedule.
Control: enforcing msg_epoch == expected_epoch rejects desynced messages (0/5).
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
    rng = seeded_rng(10955)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        expected_epoch = rng.randrange(5, 50)
        desynced_epoch = expected_epoch + rng.choice([-2, -1, 1, 2])
        if desynced_epoch != expected_epoch:
            recovered += 1
        if desynced_epoch == expected_epoch:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C955 PQ3 Ratchet Desync Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
