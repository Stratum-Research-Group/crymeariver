#!/usr/bin/env python3
"""
C820: STARK DEEP-ALI Out-of-Domain Point `z in H` Forgery
=========================================================
Models STARK DEEP-ALI: the out-of-domain evaluation point `z` MUST satisfy
`z^N != 1 mod Q` (i.e. `z not in H`). If `z in H`, then `Z_H(z) = z^N - 1 = 0`,
allowing a cheating prover to satisfy `C(z) == Q(z) * Z_H(z)` trivially (`5/5`).
Enforcing `pow(z, N, Q) != 1` rejects `z in H` (`0/5`).

Primitive : stark deep ali z in domain
Technique : C820: STARK DEEP-ALI Out-of-Domain Point `z in H` Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c820_stark_deep_ali_z_in_domain.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
Q = 65537
N = 16
G_H = pow(3, (Q - 1) // N, Q)


def verify_deep_ali(z: int, enforce_ood: bool) -> bool:
    zh = (pow(z, N, Q) - 1) % Q
    if enforce_ood and zh == 0:
        return False
    return zh == 0


def main() -> dict[str, int]:
    rng = seeded_rng(10820)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        z_in_h = pow(G_H, rng.randrange(1, N), Q)
        if verify_deep_ali(z_in_h, enforce_ood=False):
            recovered += 1
        if verify_deep_ali(z_in_h, enforce_ood=True):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C820 STARK DEEP-ALI z in Domain: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
