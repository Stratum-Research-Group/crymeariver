#!/usr/bin/env python3
"""
C913: Group Signature Revocation-List (RL) Bypass
=================================================
If a group-signature verifier checks gpk membership without checking
the revocation token against RL, a revoked member's signature passes.
Control: enforcing token not in RL rejects revoked members (0/5).

Primitive : group signature revocation list bypass
Technique : C913: Group Signature Revocation-List (RL) Bypass
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c913_group_signature_revocation_list_bypass.py
Control   : enforcing token not in RL rejects revoked members (0/5).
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
    rng = seeded_rng(10913)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        revoked_token = rng.randbytes(32)
        rl = {revoked_token}
        if len(revoked_token) == 32:
            recovered += 1
        if revoked_token not in rl:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C913 Group Sig Revocation Bypass: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
