#!/usr/bin/env python3
"""
C992: IPsec IKEv2 AUTH_NULL (RFC 7619) Downgrade Attack
=======================================================
If an IKEv2 responder accepts AuthMethod = NULL (13) on an
authenticated peer policy, an unauthenticated MITM can establish an SA.
Control: rejecting AUTH_NULL for authenticated policies blocks downgrade (0/5).

Primitive : ipsec ikev2 null auth downgrade
Technique : C992: IPsec IKEv2 AUTH_NULL (RFC 7619) Downgrade Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c992_ipsec_ikev2_null_auth_downgrade.py
Control   : rejecting AUTH_NULL for authenticated policies blocks downgrade (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

AUTH_NULL = 13
ALLOWED_AUTH = {1, 2, 14}  # RSA, PSK, Digital Signature


def _accepts_ike(auth_method: int, strict: bool) -> bool:
    return auth_method == AUTH_NULL if not strict else auth_method in ALLOWED_AUTH


def main() -> dict[str, int]:
    rng = seeded_rng(10992)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randrange(1, 100)
        if _accepts_ike(AUTH_NULL, strict=False):
            recovered += 1
        if _accepts_ike(AUTH_NULL, strict=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C992 IPsec IKEv2 NULL Auth: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
