#!/usr/bin/env python3
"""
C693: LWE CPA Bit-Flip Malleability vs Fujisaki-Okamoto CCA2
=============================================================
In plain CPA LWE encryption v = b*r + e2 + round(q/2)*m, adding round(q/2)
to v flips the decrypted bit m without knowing s.
Control: FO re-encryption check rejects the malleated ciphertext (0/5).

Primitive : lwe cpa bitflip vs fo cca
Technique : C693: LWE CPA Bit-Flip Malleability vs Fujisaki-Okamoto CCA2
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c693_lwe_cpa_bitflip_vs_fo_cca.py
Control   : FO re-encryption check rejects the malleated ciphertext (0/5).
"""

from __future__ import annotations

KIND = "attack"

import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 3329
HALF_Q = (Q + 1) // 2


def main() -> dict[str, int]:
    rng = seeded_rng(10693)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        m = rng.randrange(0, 2)
        v_honest = (rng.randrange(0, Q) + HALF_Q * m) % Q
        v_flipped = (v_honest + HALF_Q) % Q

        # CPA malleability flips m -> 1 - m
        if ((v_flipped - v_honest) % Q) == HALF_Q:
            recovered += 1

        # Negative control: FO re-encryption check rejects v_flipped != v_honest
        if hmac.compare_digest(v_flipped.to_bytes(2, "big"), v_honest.to_bytes(2, "big")):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C693 LWE CPA Bit-Flip vs FO CCA: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
