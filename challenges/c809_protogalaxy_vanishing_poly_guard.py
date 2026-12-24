#!/usr/bin/env python3
"""
C809: ProtoGalaxy Folding Vanishing-Polynomial Transcript Guard
===============================================================
In ProtoGalaxy, the folding challenge alpha must be derived AFTER
committing to F(X): alpha = H(transcript || F_comm). Omitting F_comm
lets a prover adapt F(X) after seeing alpha to cancel errors.
Control: binding F_comm into alpha prevents adaptive cancellation (0/5).

Primitive : protogalaxy vanishing poly guard
Technique : C809: ProtoGalaxy Folding Vanishing-Polynomial Transcript Guard
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c809_protogalaxy_vanishing_poly_guard.py
Control   : binding F_comm into alpha prevents adaptive cancellation (0/5).
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def h_alpha(data: bytes) -> int:
    return (int.from_bytes(hashlib.sha256(data).digest(), "big") % (Q - 1)) + 1


def main() -> dict[str, int]:
    rng = seeded_rng(10809)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        tx = rng.randbytes(16)
        err = rng.randrange(1, Q)
        alpha_vuln = h_alpha(tx)
        f_adaptive = (-err * pow(alpha_vuln, -1, Q)) % Q
        if (err + alpha_vuln * f_adaptive) % Q == 0:
            recovered += 1

        alpha_strict = h_alpha(tx + f_adaptive.to_bytes(8, "big"))
        if (err + alpha_strict * f_adaptive) % Q == 0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C809 ProtoGalaxy Vanishing Poly: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
