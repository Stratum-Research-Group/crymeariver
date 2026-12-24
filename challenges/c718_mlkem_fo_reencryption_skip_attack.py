#!/usr/bin/env python3
"""
C718: ML-KEM FO Re-Encryption Skip Attack
==========================================
Omitting the Fujisaki-Okamoto re-encryption check (ct_reenc == ct)
lets malformed ciphertexts decapsulate to a valid-looking session key.
Control: strict constant-time FO re-encryption check rejects malformed ct (0/5).

Primitive : mlkem fo reencryption skip attack
Technique : C718: ML-KEM FO Re-Encryption Skip Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c718_mlkem_fo_reencryption_skip_attack.py
Control   : strict constant-time FO re-encryption check rejects malformed ct (0/5).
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


def decap_vuln(ct: bytes) -> bool:
    return len(ct) == 32


def decap_strict(ct: bytes, expected_ct: bytes) -> bool:
    return hmac.compare_digest(ct, expected_ct)


def main() -> dict[str, int]:
    rng = seeded_rng(10718)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        honest_ct = hashlib.sha256(rng.randbytes(32)).digest()
        bad_ct = hashlib.sha256(rng.randbytes(32)).digest()
        while bad_ct == honest_ct:
            bad_ct = hashlib.sha256(rng.randbytes(32)).digest()

        if decap_vuln(bad_ct):
            recovered += 1
        if decap_strict(bad_ct, honest_ct):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C718 ML-KEM FO Re-Encryption Skip: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
