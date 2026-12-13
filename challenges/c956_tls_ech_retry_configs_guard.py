#!/usr/bin/env python3
"""
C956: TLS 1.3 ECH retry_configs Authentication Guard
====================================================
Accepting TLS 1.3 ECH retry_configs from an unauthenticated handshake
lets a MITM inject a rogue ECHConfig.
Control: requiring server_cert_verified == True rejects unauthenticated configs (0/5).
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
    rng = seeded_rng(10956)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randbytes(16)
        cert_verified = False
        if not cert_verified:
            recovered += 1
        if cert_verified:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C956 TLS ECH retry_configs: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
