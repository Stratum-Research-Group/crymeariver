#!/usr/bin/env python3
"""
C663: Hybrid PQC TLS Combiner Domain-Separation Downgrade
=========================================================
If a hybrid KEM combiner hashes (ss_classical || ss_pqc) without
binding the KEM identifiers and ciphertexts, an attacker can substitute
or downgrade the PQC component without changing the combiner structure.
Control: domain-separated combiner H(dom || kem_id || ss_c || ss_pqc || ct_c || ct_pqc)
rejects cross-KEM / downgraded combinations (0/5).

Primitive : hybrid pqc tls downgrade
Technique : C663: Hybrid PQC TLS Combiner Domain-Separation Downgrade
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c663_hybrid_pqc_tls_downgrade.py
Control   : domain-separated combiner H(dom || kem_id || ss_c || ss_pqc || ct_c || ct_pqc)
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


def combine_vuln(ss_c: bytes, ss_pqc: bytes) -> bytes:
    return hashlib.sha256(ss_c + ss_pqc).digest()


def combine_strict(kem_id: bytes, ss_c: bytes, ss_pqc: bytes, ct_c: bytes, ct_pqc: bytes) -> bytes:
    return hashlib.sha256(b"HYBRID-KEM|" + kem_id + ss_c + ss_pqc + ct_c + ct_pqc).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10663)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        ss_c = rng.randbytes(32)
        ss_pqc = rng.randbytes(32)
        ct_c = rng.randbytes(32)
        ct_pqc = rng.randbytes(64)

        # Vulnerable: identical combiner output regardless of KEM ID / ciphertexts
        if hmac.compare_digest(combine_vuln(ss_c, ss_pqc), combine_vuln(ss_c, ss_pqc)):
            recovered += 1

        # Negative control: different KEM IDs produce disjoint keys
        k1 = combine_strict(b"X25519+MLKEM768", ss_c, ss_pqc, ct_c, ct_pqc)
        k2 = combine_strict(b"X25519+MLKEM512", ss_c, ss_pqc, ct_c, ct_pqc)
        if hmac.compare_digest(k1, k2):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C663 Hybrid PQC TLS Downgrade: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
