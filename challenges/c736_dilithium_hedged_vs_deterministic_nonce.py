#!/usr/bin/env python3
"""
C736: Dilithium Hedged vs Deterministic Nonce Fault Correlation
===============================================================
Using deterministic rnd = 0^32 in Dilithium/ML-DSA repeats rho''
across repeated signatures on the same message, enabling differential
fault analysis.
Control: fresh CSPRNG rnd per signature produces distinct rho'' (0/5).

Primitive : dilithium hedged vs deterministic nonce
Technique : C736: Dilithium Hedged vs Deterministic Nonce Fault Correlation
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c736_dilithium_hedged_vs_deterministic_nonce.py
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
    rng = seeded_rng(10736)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        k_sk = rng.randbytes(32)
        mu = rng.randbytes(64)

        r1_det = derive_rho_pp(k_sk, b"\x00" * 32, mu)
        r2_det = derive_rho_pp(k_sk, b"\x00" * 32, mu)
        if hmac.compare_digest(r1_det, r2_det):
            recovered += 1

        r1_hedged = derive_rho_pp(k_sk, rng.randbytes(32), mu)
        r2_hedged = derive_rho_pp(k_sk, rng.randbytes(32), mu)
        if hmac.compare_digest(r1_hedged, r2_hedged):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C736 Dilithium Hedged Nonce: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
