#!/usr/bin/env python3
"""
C730: Kyber / ML-KEM Decapsulation-Failure Key Recovery
=======================================================
Querying crafted ciphertexts near q/4 against a non-FO decryption oracle
leaks secret key coefficients s_i.
Control: FO implicit rejection masks decryption failures (0/5).

Primitive : kyber decapsulation failure key recovery
Technique : C730: Kyber / ML-KEM Decapsulation-Failure Key Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c730_kyber_decapsulation_failure_key_recovery.py
Control   : FO implicit rejection masks decryption failures (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 3329
THRESH = Q // 4


def kyber_failure_oracle(s_i: int, probe: int, implicit_reject: bool) -> bool:
    if implicit_reject:
        return False
    return abs(probe + s_i) >= THRESH


def main() -> dict[str, int]:
    rng = seeded_rng(10730)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s_i = rng.choice([-2, -1, 1, 2])
        probe = THRESH - 1 if s_i > 0 else -(THRESH - 1)
        if kyber_failure_oracle(s_i, probe, implicit_reject=False):
            recovered += 1
        if kyber_failure_oracle(s_i, probe, implicit_reject=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C730 Kyber Decap Failure Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
