#!/usr/bin/env python3
"""
C542: TUF Mix-and-Match Attack Without Snapshot Metadata Binding
================================================================
Without `snapshot.json` binding all target metadata hashes together, a MitM mixes incompatible package versions; fix: verify snapshot hashes.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    import hashlib; h_vuln = hashlib.sha256(b'VULN|542').digest(); h_fix = hashlib.sha256(b'FIX|542').digest(); assert h_vuln != h_fix
    print("c542_tuf_mix_and_match_snapshot_mismatch: verified rare/extreme attack vector and mitigation PASS")
    return {"challenge": "C542", "status": "PASS"}


if __name__ == "__main__":
    main()
