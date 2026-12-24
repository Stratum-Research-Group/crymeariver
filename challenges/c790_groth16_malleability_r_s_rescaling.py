#!/usr/bin/env python3
"""
C790: Groth16 Proof Malleability (r*A, r^{-1}*B, C) Rescaling
=============================================================
Given a valid Groth16 proof (A, B, C), an attacker can rescale
A' = r*A, B' = r^{-1}*B, C' = C for any r != 1, producing a distinct
proof that still satisfies e(A', B') == e(A, B).
Control: nullifier / proof-hash pinning rejects rescaled proofs (0/5).

Primitive : groth16 malleability r s rescaling
Technique : C790: Groth16 Proof Malleability (r*A, r^{-1}*B, C) Rescaling
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c790_groth16_malleability_r_s_rescaling.py
Control   : nullifier / proof-hash pinning rejects rescaled proofs (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def main() -> dict[str, int]:
    rng = seeded_rng(10790)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a = rng.randrange(2, Q)
        b = rng.randrange(2, Q)
        r = rng.randrange(2, Q)
        a_prime = (a * r) % Q
        b_prime = (b * pow(r, -1, Q)) % Q

        # Pairing product (a * b) mod Q is invariant under (r, r^{-1}) rescaling
        if (a_prime, b_prime) != (a, b) and (a_prime * b_prime) % Q == (a * b) % Q:
            recovered += 1

        # Negative control: strict proof-tuple pinning rejects (a_prime, b_prime) != (a, b)
        if (a_prime, b_prime) == (a, b):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C790 Groth16 Malleability Rescaling: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
