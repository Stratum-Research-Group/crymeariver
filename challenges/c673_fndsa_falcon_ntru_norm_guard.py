#!/usr/bin/env python3
"""
C673: FN-DSA (Falcon) NTRU Signature l2-Norm Guard
==================================================
In FN-DSA / Falcon, a signature (s1, s2) must satisfy
s1 + h*s2 == H(r || m) (mod q) AND ||s1||_2^2 + ||s2||_2^2 <= beta^2.
Omitting the l2-norm check lets any attacker forge (H(r || m), 0).
Control: strict l2-norm check rejects trivial (H(r || m), 0) forgeries (0/5).

Primitive : fndsa falcon ntru norm guard
Technique : C673: FN-DSA (Falcon) NTRU Signature l2-Norm Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c673_fndsa_falcon_ntru_norm_guard.py
Control   : strict l2-norm check rejects trivial (H(r || m), 0) forgeries (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 12289
BETA_SQ = 1000


def verify_vuln(s1: int, s2: int, h_pk: int, c_hash: int) -> bool:
    return (s1 + h_pk * s2) % Q == c_hash % Q


def verify_strict(s1: int, s2: int, h_pk: int, c_hash: int) -> bool:
    if (s1 + h_pk * s2) % Q != c_hash % Q:
        return False
    return (s1 * s1 + s2 * s2) <= BETA_SQ


def main() -> dict[str, int]:
    rng = seeded_rng(10673)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        h_pk = rng.randrange(2, Q)
        c_hash = rng.randrange(100, Q)
        # Trivial forgery without knowing NTRU trapdoor: s1 = c_hash, s2 = 0
        s1_forged, s2_forged = c_hash, 0

        if verify_vuln(s1_forged, s2_forged, h_pk, c_hash):
            recovered += 1
        if verify_strict(s1_forged, s2_forged, h_pk, c_hash):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C673 FN-DSA Falcon NTRU Norm Guard: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
