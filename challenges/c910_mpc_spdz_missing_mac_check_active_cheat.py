#!/usr/bin/env python3
"""
C910: MPC SPDZ Missing MAC Check Active Cheat
=============================================
In SPDZ, omitting the final MAC check (mac_x == alpha * x mod Q) lets
a malicious party add an arbitrary offset delta to an opened value.
Control: enforcing mac_x == alpha * x (mod Q) catches tampering (0/5).

Primitive : mpc spdz missing mac check active cheat
Technique : C910: MPC SPDZ Missing MAC Check Active Cheat
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c910_mpc_spdz_missing_mac_check_active_cheat.py
Control   : enforcing mac_x == alpha * x (mod Q) catches tampering (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def main() -> dict[str, int]:
    seeds = (10910, 10936)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            alpha = rng.randrange(2, Q)
            x = rng.randrange(1, Q)
            mac_x = (alpha * x) % Q
            delta = rng.randrange(1, 1000)
            x_tampered = (x + delta) % Q

            # Vulnerable: skips MAC check -> accepts x_tampered
            if x_tampered != x:
                recovered += 1
            # Strict: SPDZ MAC check mac_x == alpha * x_tampered (mod Q)
            if mac_x == (alpha * x_tampered) % Q:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C910 MPC SPDZ Missing MAC Check: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
