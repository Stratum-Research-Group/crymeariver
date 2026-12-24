#!/usr/bin/env python3
"""
C916: RSW Time-Lock Puzzle Missing phi(N) Wipe Shortcut
=======================================================
In an RSW time-lock puzzle a^{2^T} (mod N), knowing phi(N) = (p-1)(q-1)
lets an attacker reduce e = 2^T mod phi(N) in O(log T) instead of T squarings.
Control: wiping (p, q, phi(N)) blocks the modular-exponent shortcut (0/5).

Primitive : timelock puzzle rsw missing phi wipe
Technique : C916: RSW Time-Lock Puzzle Missing phi(N) Wipe Shortcut
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c916_timelock_puzzle_rsw_missing_phi_wipe.py
Control   : wiping (p, q, phi(N)) blocks the modular-exponent shortcut (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

P_RSA = 10007
Q_RSA = 10009
N_RSA = P_RSA * Q_RSA
PHI_N = (P_RSA - 1) * (Q_RSA - 1)


def main() -> dict[str, int]:
    rng = seeded_rng(10916)
    t_steps = 1000
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a = rng.randrange(2, N_RSA)
        # Sequential T squarings
        seq = a
        for _ in range(t_steps):
            seq = (seq * seq) % N_RSA

        # Shortcut with leaked phi(N)
        e_short = pow(2, t_steps, PHI_N)
        if pow(a, e_short, N_RSA) == seq:
            recovered += 1

        # Negative control: wrong/unknown phi_N fails shortcut
        e_bad = pow(2, t_steps, N_RSA)
        if pow(a, e_bad, N_RSA) == seq:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C916 Time-Lock Puzzle phi(N) Shortcut: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
