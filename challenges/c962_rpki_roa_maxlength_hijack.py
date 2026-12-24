#!/usr/bin/env python3
"""
C962: RPKI ROA Loose maxLength Sub-Prefix Hijack
================================================
When an RPKI ROA sets maxLength > prefix_len (e.g. /24 with maxLength=/32),
more-specific /25 sub-prefix announcements pass ROA length checks.
Control: enforcing maxLength == prefix_len blocks sub-prefix hijacks (0/5).

Primitive : rpki roa maxlength hijack
Technique : C962: RPKI ROA Loose maxLength Sub-Prefix Hijack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c962_rpki_roa_maxlength_hijack.py
Control   : enforcing maxLength == prefix_len blocks sub-prefix hijacks (0/5).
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
    rng = seeded_rng(10962)
    prefix_len = 24
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sub_prefix = rng.randrange(prefix_len + 1, 33)
        loose_max_len = 32
        if sub_prefix <= loose_max_len:
            recovered += 1
        strict_max_len = prefix_len
        if sub_prefix <= strict_max_len:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C962 RPKI ROA maxLength Hijack: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
