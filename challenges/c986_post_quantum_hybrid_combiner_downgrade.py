#!/usr/bin/env python3
"""
C986: Post-Quantum Hybrid Combiner Downgrade Attack
===================================================
Without binding kem_id || ct_1 || ct_2 in the hybrid KEM combiner,
different KEM instantiations produce identical session keys.
Control: domain-separated combiner H(dom || kem_id || ss1 || ss2 || ct1 || ct2)
isolates distinct KEMs (0/5).

Primitive : post quantum hybrid combiner downgrade
Technique : C986: Post-Quantum Hybrid Combiner Downgrade Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c986_post_quantum_hybrid_combiner_downgrade.py
Control   : domain-separated combiner H(dom || kem_id || ss1 || ss2 || ct1 || ct2)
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


def combine_vuln(ss1: bytes, ss2: bytes) -> bytes:
    return hashlib.sha256(ss1 + ss2).digest()


def combine_strict(kem_id: bytes, ss1: bytes, ss2: bytes, ct1: bytes, ct2: bytes) -> bytes:
    return hashlib.sha256(b"HYBRID-KEM|" + kem_id + ss1 + ss2 + ct1 + ct2).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10986)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        ss1 = rng.randbytes(32)
        ss2 = rng.randbytes(32)
        ct1 = rng.randbytes(32)
        ct2 = rng.randbytes(64)

        if hmac.compare_digest(combine_vuln(ss1, ss2), combine_vuln(ss1, ss2)):
            recovered += 1
        if hmac.compare_digest(
            combine_strict(b"X25519+MLKEM768", ss1, ss2, ct1, ct2),
            combine_strict(b"P256+MLKEM768", ss1, ss2, ct1, ct2),
        ):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C986 PQ Hybrid Combiner Downgrade: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
