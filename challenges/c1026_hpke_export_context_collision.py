#!/usr/bin/env python3
"""
C1026: HPKE Exporter Context Domain-Separation Collision Attack
===============================================================
Models RFC 9180 Sec. 5.3: HPKE `Export(exporter_context, L)` derives
subkeys via `LabeledExpand(exporter_secret, "sec", exporter_context, L)`.
If an application omits `exporter_context` (or passes an empty/shared context
across two distinct purposes), two unrelated subsystems derive the exact same
key, enabling cross-protocol key reuse. Distinct contexts isolate keys 100%.

Primitive : hpke export context collision
Technique : C1026: HPKE Exporter Context Domain-Separation Collision Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1026_hpke_export_context_collision.py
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

KIND = "attack"


def hpke_export(exporter_secret: bytes, context: bytes) -> bytes:
    return hmac.new(exporter_secret, b"HPKE-v1|sec|" + context, hashlib.sha256).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(1026)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        exp_secret = rng.randbytes(32)
        # Unguarded: both subsystems use empty context b""
        k_auth_vuln = hpke_export(exp_secret, b"")
        k_enc_vuln = hpke_export(exp_secret, b"")
        if k_auth_vuln == k_enc_vuln:
            recovered += 1

        # Guarded: domain-separated exporter_context strings
        k_auth_strict = hpke_export(exp_secret, b"app-auth-v1")
        k_enc_strict = hpke_export(exp_secret, b"app-enc-v1")
        if k_auth_strict == k_enc_strict:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1026 HPKE Export Context Collision: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
