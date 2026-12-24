#!/usr/bin/env python3
"""
C838: Halo2 IPA Missing Blinding Factor Zero-Knowledge Leak
===========================================================
Committing to a polynomial C = <a, G> + r * H with r = 0 (missing
blinding factor) produces deterministic commitments for identical
witnesses, breaking zero-knowledge.
Control: fresh CSPRNG blinding factor r randomizes commitments (0/5).

Primitive : halo2 ipa missing blind zero knowledge
Technique : C838: Halo2 IPA Missing Blinding Factor Zero-Knowledge Leak
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c838_halo2_ipa_missing_blind_zero_knowledge.py
Control   : fresh CSPRNG blinding factor r randomizes commitments (0/5).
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
P = 2 * Q + 1
G = 4
H = 9


def commit(a_val: int, r_blind: int) -> int:
    return (pow(G, a_val, P) * pow(H, r_blind, P)) % P


def main() -> dict[str, int]:
    rng = seeded_rng(10838)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        a_val = rng.randrange(2, Q)
        # Vulnerable: r = 0 leaks identical commitment
        c1_unblinded = commit(a_val, 0)
        c2_unblinded = commit(a_val, 0)
        if c1_unblinded == c2_unblinded:
            recovered += 1
        # Negative control: fresh blinding factors r1 != r2
        r1 = rng.randrange(2, Q)
        r2 = rng.randrange(2, Q)
        while r2 == r1:
            r2 = rng.randrange(2, Q)
        if commit(a_val, r1) == commit(a_val, r2):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C838 Halo2 IPA Missing Blind ZK: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
