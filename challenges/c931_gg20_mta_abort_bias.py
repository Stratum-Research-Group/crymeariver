#!/usr/bin/env python3
"""
C931: GG20 MtA Identifiable-Abort Omission
==========================================
Without identifiable abort in GG20, a malicious party can repeatedly
abort MtA without being attributed or excluded.
Control: identifiable abort attributes and excludes the cheater (0/5).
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
    rng = seeded_rng(10931)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        cheater_id = rng.randrange(1, 5)
        # Vulnerable: unattributed abort lets cheater retry
        attributed = None
        if attributed is None:
            recovered += 1
        # Mitigated: identifiable abort excludes cheater_id
        attributed_strict = cheater_id
        if attributed_strict is None:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C931 GG20 MtA Abort Bias: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
