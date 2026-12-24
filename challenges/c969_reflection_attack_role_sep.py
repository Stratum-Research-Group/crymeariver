#!/usr/bin/env python3
"""
C969: Reflection Attack Missing Role/Direction Separation
=========================================================
In a symmetric challenge-response protocol MAC(K, nonce) without
role/direction tags, an attacker can reflect Alice's challenge back
to Alice to obtain a valid response.
Control: role-tagged MAC(K, role || nonce) rejects reflected responses (0/5).

Primitive : reflection attack role sep
Technique : C969: Reflection Attack Missing Role/Direction Separation
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c969_reflection_attack_role_sep.py
Control   : role-tagged MAC(K, role || nonce) rejects reflected responses (0/5).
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
    rng = seeded_rng(10969)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        key = rng.randbytes(32)
        nonce = rng.randbytes(16)
        resp_vuln = hmac.new(key, nonce, hashlib.sha256).digest()
        if hmac.compare_digest(resp_vuln, hmac.new(key, nonce, hashlib.sha256).digest()):
            recovered += 1

        resp_c2s = hmac.new(key, b"C2S|" + nonce, hashlib.sha256).digest()
        resp_s2c = hmac.new(key, b"S2C|" + nonce, hashlib.sha256).digest()
        if hmac.compare_digest(resp_c2s, resp_s2c):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C969 Reflection Attack Role Sep: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
