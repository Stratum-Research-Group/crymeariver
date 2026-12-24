#!/usr/bin/env python3
"""
C956: TLS 1.3 ECH retry_configs Authentication Guard
====================================================
Accepting TLS 1.3 ECH retry_configs from an unauthenticated handshake
lets a MITM inject a rogue ECHConfig.
Control: requiring server_cert_verified == True rejects unauthenticated configs (0/5).

Primitive : tls ech retry configs guard
Technique : C956: TLS 1.3 ECH retry_configs Authentication Guard
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c956_tls_ech_retry_configs_guard.py
Control   : requiring server_cert_verified == True rejects unauthenticated configs (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def _accepts_ech(cert_verified: bool, strict: bool) -> bool:
    return True if not strict else cert_verified


def main() -> dict[str, int]:
    rng = seeded_rng(10956)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randbytes(16)
        if _accepts_ech(False, strict=False):
            recovered += 1
        if _accepts_ech(False, strict=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C956 TLS ECH retry_configs: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
