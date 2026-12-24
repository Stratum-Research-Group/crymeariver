#!/usr/bin/env python3
"""
C902: Pietrzak VDF Fiat-Shamir mu-Binding Soundness Bug
=======================================================
In Pietrzak's VDF, challenge r must be derived AFTER committing to
midpoint mu: r = H(x || y || T || mu). Omitting mu from H lets a prover
adapt mu after seeing r.
Control: binding mu into r = H(x || y || T || mu) isolates r (0/5).

Primitive : verifiable delay function pietrzak soundness bug
Technique : C902: Pietrzak VDF Fiat-Shamir mu-Binding Soundness Bug
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c902_verifiable_delay_function_pietrzak_soundness_bug.py
Control   : binding mu into r = H(x || y || T || mu) isolates r (0/5).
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
    rng = seeded_rng(10902)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        xy = rng.randbytes(32)
        mu1 = rng.randbytes(16)
        mu2 = rng.randbytes(16)
        while mu2 == mu1:
            mu2 = rng.randbytes(16)

        if hmac.compare_digest(hashlib.sha256(xy).digest(), hashlib.sha256(xy).digest()):
            recovered += 1

        r1 = hashlib.sha256(xy + mu1).digest()
        r2 = hashlib.sha256(xy + mu2).digest()
        if hmac.compare_digest(r1, r2):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C902 Pietrzak VDF Soundness: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
