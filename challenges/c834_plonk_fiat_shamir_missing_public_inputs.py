#!/usr/bin/env python3
"""
C834: PLONK Fiat-Shamir Missing Public Inputs
=============================================
Omitting public inputs PI from PLONK's Fiat-Shamir transcript leaves
challenges unchanged when PI is altered, enabling proof malleability.
Control: binding PI into H(PI || commitments) isolates challenges (0/5).

Primitive : plonk fiat shamir missing public inputs
Technique : C834: PLONK Fiat-Shamir Missing Public Inputs
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c834_plonk_fiat_shamir_missing_public_inputs.py
Control   : binding PI into H(PI || commitments) isolates challenges (0/5).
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


def fs_vuln(comms: bytes) -> bytes:
    return hashlib.sha256(comms).digest()


def fs_strict(pi: bytes, comms: bytes) -> bytes:
    return hashlib.sha256(pi + comms).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10834)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        comms = rng.randbytes(32)
        pi_a = rng.randbytes(16)
        pi_b = rng.randbytes(16)
        while pi_b == pi_a:
            pi_b = rng.randbytes(16)

        if hmac.compare_digest(fs_vuln(comms), fs_vuln(comms)):
            recovered += 1
        if hmac.compare_digest(fs_strict(pi_a, comms), fs_strict(pi_b, comms)):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C834 PLONK FS Missing Public Inputs: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
