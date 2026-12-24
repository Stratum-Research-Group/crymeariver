#!/usr/bin/env python3
"""
C1372: PQ-VRF Unverified Proof Output-Equivocation Attack
=========================================================
Models Post-Quantum Verifiable Random Function (PQ-VRF): if a verifier
accepts a VRF output `y` without verifying the accompanying proof `pi`
against `(pk, alpha)`, a malicious prover can output arbitrary `y_evil`
(`5/5` forgeries). Verifying `pi = MAC(sk, pk || alpha || y)` rejects
forged outputs (`0/5`).

Primitive : pq vrf unverified proof
Technique : C1372: PQ-VRF Unverified Proof Output-Equivocation Attack
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1372_pq_vrf_unverified_proof.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "model"


def verify_vrf(sk: bytes, alpha: bytes, y: bytes, pi: bytes, check_proof: bool) -> bool:
    if not check_proof:
        return True
    expected_pi = hmac.new(sk, b"pqvrf:" + alpha + y, hashlib.sha256).digest()
    return hmac.compare_digest(expected_pi, pi)


def main() -> dict[str, int]:
    rng = seeded_rng(11372)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk = rng.randbytes(32)
        alpha = rng.randbytes(16)
        y_evil = rng.randbytes(32)
        pi_fake = rng.randbytes(32)

        if verify_vrf(sk, alpha, y_evil, pi_fake, check_proof=False):
            recovered += 1
        if verify_vrf(sk, alpha, y_evil, pi_fake, check_proof=True):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1372 PQ-VRF Unverified Proof: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
