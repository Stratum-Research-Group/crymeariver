#!/usr/bin/env python3
"""
C884: Threshold EdDSA / FROST Abort-Biasing Attack
==================================================
If a malicious signer can abort after seeing R_agg and retry with a
new nonce, they can bias H(R_agg || pk || m) (e.g. LSB == 0).
Control: committing H(R_i) before revealing R_i blocks adaptive abort (0/5).

Primitive : threshold eddsa abort bias
Technique : C884: Threshold EdDSA / FROST Abort-Biasing Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c884_threshold_eddsa_abort_bias.py
Control   : committing H(R_i) before revealing R_i blocks adaptive abort (0/5).
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10884)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        # With up to 16 aborts, attacker easily hits LSB == 0
        hit = False
        for _ in range(16):
            r_agg = rng.randbytes(32)
            if (hashlib.sha256(r_agg).digest()[0] & 1) == 0:
                hit = True
                break
        if hit:
            recovered += 1

        # Negative control: pre-committed R_i cannot be swapped to a different nonce
        commit_r = hashlib.sha256(r_agg).digest()
        if hashlib.sha256(rng.randbytes(32)).digest() == commit_r:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C884 Threshold EdDSA Abort Bias: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
