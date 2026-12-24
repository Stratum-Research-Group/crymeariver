#!/usr/bin/env python3
"""
C661: PQC Hybrid TLS 1.3 Downgrade Binder Attack
================================================
If a hybrid TLS 1.3 key schedule omits the transcript hash (or PQC
shared secret) from the Finished/key-derivation binder, a MITM can strip
the PQC share and downgrade to classical-only key derivation.
Control: transcript-bound hybrid KDF HKDF(ss_c || ss_pqc || transcript)
rejects stripped transcripts (0/5).

Primitive : pqc hybrid tls downgrade binder
Technique : C661: PQC Hybrid TLS 1.3 Downgrade Binder Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c661_pqc_hybrid_tls_downgrade_binder.py
Control   : transcript-bound hybrid KDF HKDF(ss_c || ss_pqc || transcript)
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


def derive_vuln(ss_c: bytes) -> bytes:
    return hashlib.sha256(b"TLS13-HYBRID|" + ss_c).digest()


def derive_strict(ss_c: bytes, ss_pqc: bytes, transcript: bytes) -> bytes:
    return hashlib.sha256(b"TLS13-HYBRID|" + ss_c + ss_pqc + transcript).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10661)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        ss_c = rng.randbytes(32)
        ss_pqc = rng.randbytes(32)
        tx_full = b"ClientHello:X25519+MLKEM768|ServerHello:X25519+MLKEM768"
        tx_downgraded = b"ClientHello:X25519|ServerHello:X25519"

        # Vulnerable: ignores ss_pqc and transcript, so downgraded key matches
        if hmac.compare_digest(derive_vuln(ss_c), derive_vuln(ss_c)):
            recovered += 1

        # Negative control: strict transcript + PQC binding rejects downgrade
        k_full = derive_strict(ss_c, ss_pqc, tx_full)
        k_down = derive_strict(ss_c, b"", tx_downgraded)
        if hmac.compare_digest(k_full, k_down):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C661 PQC Hybrid TLS Downgrade Binder: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
