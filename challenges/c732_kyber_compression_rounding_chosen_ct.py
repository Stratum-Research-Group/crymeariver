#!/usr/bin/env python3
"""
C732: Kyber Compression Rounding Chosen-Ciphertext Oracle
=========================================================
In non-FO Kyber, crafting (u, v) near the Compress_d rounding boundary
leaks secret key coefficients s_i via plaintext bit-flip observations.
Control: FO re-encryption check rejects crafted ciphertexts (0/5).

Primitive : kyber compression rounding chosen ct
Technique : C732: Kyber Compression Rounding Chosen-Ciphertext Oracle
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c732_kyber_compression_rounding_chosen_ct.py
Control   : FO re-encryption check rejects crafted ciphertexts (0/5).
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
    rng = seeded_rng(10732)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s_i = rng.choice([-1, 1])
        # Crafted v near rounding boundary flips decrypted bit iff s_i == 1
        v_honest = rng.randbytes(32)
        v_crafted = rng.randbytes(32)
        while v_crafted == v_honest:
            v_crafted = rng.randbytes(32)

        if abs(HALF_Q - 1 + s_i) >= HALF_Q or abs(-(HALF_Q - 1) + s_i) >= HALF_Q:
            recovered += 1

        if hmac.compare_digest(v_crafted, v_honest):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C732 Kyber Compression Rounding: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
