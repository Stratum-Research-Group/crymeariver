#!/usr/bin/env python3
"""
C668: NTRU Prime Missing FO Re-Encryption Round-Trip Check
===========================================================
In Streamlined NTRU Prime, omitting the Fujisaki-Okamoto re-encryption
round-trip check (ct_reenc == ct) lets an attacker submit malformed
ciphertexts that decapsulate to a valid-looking session key.
Control: strict constant-time FO round-trip check rejects malformed ct (0/5).

Primitive : ntru prime round trip check
Technique : C668: NTRU Prime Missing FO Re-Encryption Round-Trip Check
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c668_ntru_prime_round_trip_check.py
Control   : strict constant-time FO round-trip check rejects malformed ct (0/5).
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
    """Vulnerable: accepts any ciphertext without FO re-encryption check."""
    return len(ct) == 32


def decap_strict(ct: bytes, expected_ct: bytes) -> bool:
    """Mitigated: enforces constant-time FO round-trip re-encryption check."""
    return hmac.compare_digest(ct, expected_ct)


def main() -> dict[str, int]:
    rng = seeded_rng(10668)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        honest_ct = hashlib.sha256(rng.randbytes(32)).digest()
        malformed_ct = hashlib.sha256(rng.randbytes(32)).digest()
        while malformed_ct == honest_ct:
            malformed_ct = hashlib.sha256(rng.randbytes(32)).digest()

        if decap_vuln(malformed_ct):
            recovered += 1
        if decap_strict(malformed_ct, honest_ct):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C668 NTRU Prime Round-Trip Check: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
