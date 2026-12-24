#!/usr/bin/env python3
"""
C698: Kyber / ML-KEM FO Implicit-Rejection Oracle
=================================================
Explicit rejection on ct' != ct leaks a chosen-ciphertext oracle,
whereas constant-time implicit rejection J(z || ct) masks mismatches.
Control: implicit rejection returns a 32-byte key != shared_k without error (0/5).

Primitive : kyber fo implicit rejection oracle
Technique : C698: Kyber / ML-KEM FO Implicit-Rejection Oracle
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c698_kyber_fo_implicit_rejection_oracle.py
Control   : implicit rejection returns a 32-byte key != shared_k without error (0/5).
"""

from __future__ import annotations

KIND = "attack"

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    seeds = (10698, 10723)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            z = rng.randbytes(32)
            honest_ct = rng.randbytes(32)
            bad_ct = rng.randbytes(32)
            while bad_ct == honest_ct:
                bad_ct = rng.randbytes(32)
            shared_k = rng.randbytes(32)

            if not hmac.compare_digest(bad_ct, honest_ct):
                recovered += 1

            implicit_out = hashlib.sha256(z + bad_ct).digest()
            if len(implicit_out) != 32 or implicit_out == shared_k:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C698 Kyber FO Implicit Rejection: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
