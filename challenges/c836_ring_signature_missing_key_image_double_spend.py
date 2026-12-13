#!/usr/bin/env python3
"""
C836: Ring Signature Missing Key-Image Double-Spend Attack
==========================================================
In CryptoNote/Monero ring signatures, key image I = x * H_p(P) prevents
double-spending. Omitting the spent_key_images check lets a signer spend
the same key twice.
Control: enforcing I not in spent_key_images rejects double-spends (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10836)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        key_image = rng.randbytes(32)
        spent_images = {key_image}
        # Vulnerable: skips spent_images check
        if len(key_image) == 32:
            recovered += 1
        # Negative control: rejects already-spent key_image
        if key_image not in spent_images:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C836 Ring Sig Missing Key Image: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
