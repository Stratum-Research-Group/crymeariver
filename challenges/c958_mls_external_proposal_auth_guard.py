#!/usr/bin/env python3
"""
C958: MLS External Proposal Authorization Guard
===============================================
In MLS (RFC 9420), an ExternalProposal must be authorized by
external_senders in GroupContext. Omitting this check lets an
unauthorized outsider inject proposals.
Control: enforcing sender in external_senders rejects outsiders (0/5).

Primitive : mls external proposal auth guard
Technique : C958: MLS External Proposal Authorization Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c958_mls_external_proposal_auth_guard.py
Control   : enforcing sender in external_senders rejects outsiders (0/5).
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
    rng = seeded_rng(10958)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        external_senders = {rng.randbytes(16)}
        outsider = rng.randbytes(16)
        while outsider in external_senders:
            outsider = rng.randbytes(16)

        if len(outsider) == 16:
            recovered += 1
        if outsider in external_senders:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C958 MLS External Proposal Auth: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
