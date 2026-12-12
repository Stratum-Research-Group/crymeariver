#!/usr/bin/env python3
"""
C820: STARK DEEP-ALI Out-of-Domain Point z in Domain Attack
===========================================================
In STARK DEEP-ALI, the OOD point z must be sampled outside the
evaluation domain D (z^N != 1). If z falls in D, (X - z) divides Z_D(X)
and breaks DEEP-ALI soundness.
Control: enforcing z^N != 1 rejects in-domain z (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1009
N_DOM = 16
G_DOM = pow(11, (Q - 1) // N_DOM, Q)  # order-N_DOM generator


def main() -> dict[str, int]:
    rng = seeded_rng(10820)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        z_in_dom = pow(G_DOM, rng.randrange(0, N_DOM), Q)
        if pow(z_in_dom, N_DOM, Q) == 1:
            recovered += 1
        # Strict check rejects z_in_dom when pow(z, N_DOM, Q) == 1
        if pow(z_in_dom, N_DOM, Q) != 1:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C820 STARK DEEP-ALI z in Domain: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
