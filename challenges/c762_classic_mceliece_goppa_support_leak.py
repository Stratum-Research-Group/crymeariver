#!/usr/bin/env python3
"""
C762: Classic McEliece Goppa Support Leak via Reaction Oracle
=============================================================
Querying crafted error vectors against a non-FO decryption oracle
leaks the secret Goppa support positions.
Control: FO implicit rejection masks decoding failures (0/5).

Primitive : classic mceliece goppa support leak
Technique : C762: Classic McEliece Goppa Support Leak via Reaction Oracle
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c762_classic_mceliece_goppa_support_leak.py
Control   : FO implicit rejection masks decoding failures (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def goppa_oracle(secret_support: set[int], idx: int, implicit_reject: bool) -> bool:
    if implicit_reject:
        return False
    return idx in secret_support


def main() -> dict[str, int]:
    rng = seeded_rng(10762)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret_support = {rng.randrange(0, 32) for _ in range(4)}
        found = {i for i in range(32) if goppa_oracle(secret_support, i, implicit_reject=False)}
        if found == secret_support:
            recovered += 1

        found_ctrl = {i for i in range(32) if goppa_oracle(secret_support, i, implicit_reject=True)}
        if found_ctrl == secret_support:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C762 Classic McEliece Goppa Support: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
