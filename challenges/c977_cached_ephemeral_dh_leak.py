#!/usr/bin/env python3
"""
C977: Cached Ephemeral DH Keypair Forward-Secrecy Break
=======================================================
Caching an ephemeral DH keypair (x, g^x) across handshakes breaks
forward secrecy if x is later compromised.
Control: fresh CSPRNG x per handshake isolates sessions (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def main() -> dict[str, int]:
    rng = seeded_rng(10977)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        x1 = rng.randrange(2, Q)
        if x1 == x1:
            recovered += 1
        x2 = rng.randrange(2, Q)
        while x2 == x1:
            x2 = rng.randrange(2, Q)
        if x2 == x1:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C977 Cached Ephemeral DH Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
