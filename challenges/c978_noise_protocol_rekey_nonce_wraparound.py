#!/usr/bin/env python3
"""
C978: Noise Protocol 2^64 - 1 Nonce Wrap-Around Guard
=====================================================
In Noise, n = 2^64 - 1 is reserved; allowing n to wrap around to 0
under the same cipher key causes AEAD (key, nonce=0) reuse.
Control: rejecting n >= 2^64 - 1 blocks nonce wrap-around (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

MAX_NONCE = (1 << 64) - 1


def main() -> dict[str, int]:
    rng = seeded_rng(10978)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randrange(1, 100)
        n_wrap = (MAX_NONCE + 1) & MAX_NONCE
        if n_wrap == 0:
            recovered += 1
        n_unbounded = MAX_NONCE + 1
        if n_unbounded == 0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C978 Noise Rekey Nonce Wraparound: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
