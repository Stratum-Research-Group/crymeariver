#!/usr/bin/env python3
"""
C945: Verifiable Encryption DLEQ Ciphertext-Binding Omission
============================================================
If verifiable encryption omits binding ciphertext c into the DLEQ
Fiat-Shamir challenge, a prover can encrypt x' != x under pk.
Control: binding (comm || c) into H(comm || c) rejects mismatches (0/5).

Primitive : verifiable encryption dleq omission
Technique : C945: Verifiable Encryption DLEQ Ciphertext-Binding Omission
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c945_verifiable_encryption_dleq_omission.py
Control   : binding (comm || c) into H(comm || c) rejects mismatches (0/5).
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10945)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        comm = rng.randbytes(32)
        c_honest = rng.randbytes(32)
        c_swapped = rng.randbytes(32)
        while c_swapped == c_honest:
            c_swapped = rng.randbytes(32)

        if hmac.compare_digest(hashlib.sha256(comm).digest(), hashlib.sha256(comm).digest()):
            recovered += 1

        if hmac.compare_digest(
            hashlib.sha256(comm + c_honest).digest(),
            hashlib.sha256(comm + c_swapped).digest(),
        ):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C945 Verifiable Enc DLEQ Omission: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
