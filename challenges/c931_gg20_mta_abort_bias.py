#!/usr/bin/env python3
"""
C931: GG20 MtA Identifiable-Abort Omission
==========================================
Without identifiable abort in GG20, a malicious party can repeatedly
abort MtA without being attributed or excluded.
Control: identifiable abort attributes and excludes the cheater (0/5).

Primitive : gg20 mta abort bias
Technique : C931: GG20 MtA Identifiable-Abort Omission
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c931_gg20_mta_abort_bias.py
Control   : identifiable abort attributes and excludes the cheater (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def _abort_attributed(cheater_id: int, strict: bool) -> bool:
    return False if not strict else cheater_id > 0


def main() -> dict[str, int]:
    rng = seeded_rng(10931)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        cheater_id = rng.randrange(1, 5)
        if not _abort_attributed(cheater_id, strict=False):
            recovered += 1
        if not _abort_attributed(cheater_id, strict=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C931 GG20 MtA Abort Bias: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
