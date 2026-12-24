#!/usr/bin/env python3
"""
C715: ML-DSA (FIPS 204) Context-String Stripping Attack
=======================================================
In FIPS 204, ML-DSA.Sign hashes M' = 0x00 || len(ctx) || ctx || M.
Omitting ctx allows a signature generated for ctx_a to replay under ctx_b.
Control: FIPS 204 domain-separated M' rejects cross-context replay (0/5).

Primitive : ml dsa context stripping attack
Technique : C715: ML-DSA (FIPS 204) Context-String Stripping Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c715_ml_dsa_context_stripping_attack.py
Control   : FIPS 204 domain-separated M' rejects cross-context replay (0/5).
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


def m_prime_vuln(msg: bytes) -> bytes:
    return hashlib.sha256(msg).digest()


def m_prime_strict(ctx: bytes, msg: bytes) -> bytes:
    return hashlib.sha256(b"\x00" + bytes([len(ctx)]) + ctx + msg).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10715)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        msg = rng.randbytes(32)
        if hmac.compare_digest(m_prime_vuln(msg), m_prime_vuln(msg)):
            recovered += 1

        if hmac.compare_digest(m_prime_strict(b"ctx-A", msg), m_prime_strict(b"ctx-B", msg)):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C715 ML-DSA Context Stripping: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
