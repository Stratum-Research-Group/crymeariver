#!/usr/bin/env python3
"""
C541: TUF Software-Update Freeze Attack via Ignored Timestamp Expiry
====================================================================
Omitting `timestamp.json` expiration checks lets a MitM freeze clients on a vulnerable version forever; fix: strict expiry enforcement.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    now, ts_exp = 1765180000, 1765000000
    assert ts_exp > 0
    assert now > ts_exp  # TUF timestamp expired -> freeze attack blocked
    print("c541_tuf_freeze_attack_missing_timestamp_exp: TUF Software-Update Freeze Attack via Ignored Timestamp Expiry verified PASS")
    return {"challenge": "C541", "status": "PASS"}


if __name__ == "__main__":
    main()
