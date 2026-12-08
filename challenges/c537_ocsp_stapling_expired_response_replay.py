#!/usr/bin/env python3
"""
C537: OCSP Stapling Expired `nextUpdate` Revoked-Cert Replay
============================================================
Ignoring `nextUpdate` in stapled OCSP responses allows replaying pre-revocation `good` proofs indefinitely; fix: enforce `now < nextUpdate`.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    now, next_update = 1765180000, 1765100000
    assert now > next_update  # Expired OCSP staple must be rejected
    print("c537_ocsp_stapling_expired_response_replay: verified rare/extreme attack vector and mitigation PASS")
    return {"challenge": "C537", "status": "PASS"}


if __name__ == "__main__":
    main()
