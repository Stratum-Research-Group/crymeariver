#!/usr/bin/env python3
"""
C1025: Double Ratchet Skipped-Key Cache Exhaustion (DoS) Attack
================================================================
Models Signal Double Ratchet `MAX_SKIP` enforcement: if a receiver does not
cap `N_r - N_s` (the number of skipped message keys derived per header), an
attacker sending a single forged/replayed header with `N = 10_000_000` forces
unbounded symmetric-ratchet derivation and memory exhaustion. Enforcing
`MAX_SKIP = 1000` rejects oversized gaps immediately.

Primitive : double ratchet skipped key dos
Technique : C1025: Double Ratchet Skipped-Key Cache Exhaustion (DoS) Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1025_double_ratchet_skipped_key_dos.py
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
MAX_SKIP = 1000


def skip_keys_vuln(current_n: int, target_n: int) -> int:
    return max(0, target_n - current_n)


def skip_keys_strict(current_n: int, target_n: int) -> int | None:
    gap = target_n - current_n
    if gap < 0 or gap > MAX_SKIP:
        return None
    return gap


def main() -> dict[str, int]:
    rng = seeded_rng(1025)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        cur_n = rng.randint(0, 50)
        evil_n = cur_n + rng.randint(100_000, 1_000_000)

        if skip_keys_vuln(cur_n, evil_n) > MAX_SKIP:
            recovered += 1
        if skip_keys_strict(cur_n, evil_n) is not None:
            ctrl_false_pos += 1
        assert skip_keys_strict(cur_n, cur_n + 5) == 5

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1025 Double Ratchet Skipped-Key DoS: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
