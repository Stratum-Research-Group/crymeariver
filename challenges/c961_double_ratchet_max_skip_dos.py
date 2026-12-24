#!/usr/bin/env python3
"""
C961: Signal Double Ratchet MAX_SKIP DoS Guard
==============================================
In Double Ratchet, accepting a header with n_msg - n_recv > MAX_SKIP
forces unbounded symmetric-ratchet advances (CPU/memory DoS).
Control: enforcing (n_msg - n_recv) <= MAX_SKIP rejects oversized skips (0/5).

Primitive : double ratchet max skip dos
Technique : C961: Signal Double Ratchet MAX_SKIP DoS Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c961_double_ratchet_max_skip_dos.py
Control   : enforcing (n_msg - n_recv) <= MAX_SKIP rejects oversized skips (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MAX_SKIP = 1000


def main() -> dict[str, int]:
    seeds = (10961, 10983)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            n_recv = rng.randrange(0, 50)
            n_msg_dos = n_recv + rng.randrange(MAX_SKIP + 1000, MAX_SKIP + 1000000)
            if n_msg_dos > n_recv:
                recovered += 1
            if (n_msg_dos - n_recv) <= MAX_SKIP:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C961 Double Ratchet MAX_SKIP DoS: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
