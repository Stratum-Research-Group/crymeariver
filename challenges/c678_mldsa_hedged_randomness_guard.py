#!/usr/bin/env python3
"""
C678: ML-DSA (FIPS 204) Hedged-Randomness Guard
===============================================
In FIPS 204, hedged signing mixes fresh 32-byte rnd into rho''.
Using deterministic all-zero rnd = 0^32 makes repeated signatures under
fault injection identical in rho'', enabling differential fault recovery.
Control: fresh CSPRNG rnd per signature produces distinct rho'' (0/5).

Primitive : mldsa hedged randomness guard
Technique : C678: ML-DSA (FIPS 204) Hedged-Randomness Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c678_mldsa_hedged_randomness_guard.py
Control   : fresh CSPRNG rnd per signature produces distinct rho'' (0/5).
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


def derive_rho_pp(k_sk: bytes, rnd: bytes, mu: bytes) -> bytes:
    return hashlib.sha256(k_sk + rnd + mu).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10678)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        k_sk = rng.randbytes(32)
        mu = rng.randbytes(64)

        # Vulnerable: deterministic rnd = 0^32 repeats rho'' across calls
        r1_det = derive_rho_pp(k_sk, b"\x00" * 32, mu)
        r2_det = derive_rho_pp(k_sk, b"\x00" * 32, mu)
        if hmac.compare_digest(r1_det, r2_det):
            recovered += 1

        # Negative control: fresh 32-byte rnd per signature
        r1_hedged = derive_rho_pp(k_sk, rng.randbytes(32), mu)
        r2_hedged = derive_rho_pp(k_sk, rng.randbytes(32), mu)
        if hmac.compare_digest(r1_hedged, r2_hedged):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C678 ML-DSA Hedged Randomness: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
