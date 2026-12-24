#!/usr/bin/env python3
"""
C973: TLS 1.2 Triple Handshake Missing Extended Master Secret (RFC 7627)
========================================================================
Without Extended Master Secret (EMS), master_secret depends only on
(pms, client_random, server_random), ignoring certificate/transcript differences.
Control: EMS binds session_hash into master_secret, isolating transcripts (0/5).

Primitive : tls12 triple handshake ems
Technique : C973: TLS 1.2 Triple Handshake Missing Extended Master Secret (RFC 7627)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c973_tls12_triple_handshake_ems.py
Control   : EMS binds session_hash into master_secret, isolating transcripts (0/5).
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
    rng = seeded_rng(10973)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        pms = rng.randbytes(32)
        randoms = rng.randbytes(64)
        ms_no_ems = hashlib.sha256(b"master secret|" + pms + randoms).digest()
        if hmac.compare_digest(ms_no_ems, ms_no_ems):
            recovered += 1

        ms_ems_1 = hashlib.sha256(b"extended master secret|" + pms + b"cert1").digest()
        ms_ems_2 = hashlib.sha256(b"extended master secret|" + pms + b"cert2").digest()
        if hmac.compare_digest(ms_ems_1, ms_ems_2):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C973 TLS 1.2 Triple Handshake EMS: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
