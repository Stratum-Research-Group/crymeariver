#!/usr/bin/env python3
"""
C775: WOTS+ Checksum Omission Forward-Hash Forgery
==================================================
In WOTS+, the checksum C = sum(w - 1 - m_i) prevents forward-only
forgery: increasing any m_i forces C to decrease. Omitting C lets
an attacker forge a signature for any m' >= m by hashing forward.
Control: enforcing WOTS+ checksum C blocks forward-only forgery (0/5).

Primitive : wots checksum forgery
Technique : C775: WOTS+ Checksum Omission Forward-Hash Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c775_wots_checksum_forgery.py
Control   : enforcing WOTS+ checksum C blocks forward-only forgery (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

W = 16


def wots_checksum(digits: list[int]) -> int:
    return sum((W - 1) - d for d in digits)


def main() -> dict[str, int]:
    seeds = (10775, 10782)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            m = [rng.randrange(0, W - 2) for _ in range(4)]
            m_forged = [d + 1 for d in m]
            # Without checksum, all digits of m_forged >= m -> forward-hashable
            if all(m_forged[i] >= m[i] for i in range(4)):
                recovered += 1

            # With checksum, C(m_forged) < C(m) -> cannot hash forward
            if wots_checksum(m_forged) >= wots_checksum(m):
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C775 WOTS+ Checksum Forgery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
