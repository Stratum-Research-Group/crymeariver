#!/usr/bin/env python3
"""
C696: ML-DSA Missing c_tilde == H(mu || w_1) Check Forgery
==========================================================
If ML-DSA.Verify checks ||z||_inf < gamma_1 - beta without recomputing
c_tilde' = H(mu || w_1) and comparing c_tilde' == c_tilde, an attacker
can forge a valid-looking signature on any message with z = 0, c_tilde = 0.
Control: strict c_tilde' == c_tilde check rejects the forgery (0/5).

Primitive : mldsa missing ctilde check
Technique : C696: ML-DSA Missing c_tilde == H(mu || w_1) Check Forgery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c696_mldsa_missing_ctilde_check.py
Control   : strict c_tilde' == c_tilde check rejects the forgery (0/5).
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


def verify_vuln(z_norm: int, bound: int) -> bool:
    return z_norm < bound


def verify_strict(z_norm: int, bound: int, c_tilde: bytes, expected_c_tilde: bytes) -> bool:
    if z_norm >= bound:
        return False
    return hmac.compare_digest(c_tilde, expected_c_tilde)


def main() -> dict[str, int]:
    rng = seeded_rng(10696)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        mu = rng.randbytes(32)
        w1 = rng.randbytes(32)
        expected_c_tilde = hashlib.sha256(mu + w1).digest()
        forged_c_tilde = b"\x00" * 32

        if verify_vuln(0, 1 << 17):
            recovered += 1
        if verify_strict(0, 1 << 17, forged_c_tilde, expected_c_tilde):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C696 ML-DSA Missing c_tilde Check: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
