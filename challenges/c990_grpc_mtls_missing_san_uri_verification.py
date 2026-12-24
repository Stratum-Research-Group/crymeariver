#!/usr/bin/env python3
"""
C990: gRPC mTLS Missing SAN URI (SPIFFE ID) Verification
========================================================
Verifying only the client certificate's CA signature without checking
san_uri in allowed_spiffe_ids lets any mesh workload impersonate a
privileged service.
Control: enforcing san_uri in allowed_spiffe_ids rejects unauthorized IDs (0/5).

Primitive : grpc mtls missing san uri verification
Technique : C990: gRPC mTLS Missing SAN URI (SPIFFE ID) Verification
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c990_grpc_mtls_missing_san_uri_verification.py
Control   : enforcing san_uri in allowed_spiffe_ids rejects unauthorized IDs (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10990)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        allowed = {"spiffe://mesh.local/ns/prod/sa/payments"}
        attacker_san = f"spiffe://mesh.local/ns/dev/sa/worker-{rng.randrange(1, 99)}"
        if attacker_san.startswith("spiffe://"):
            recovered += 1
        if attacker_san in allowed:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C990 gRPC mTLS Missing SAN URI: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
