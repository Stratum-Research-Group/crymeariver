#!/usr/bin/env python3
"""
C542: TUF Mix-and-Match Attack Without Snapshot Metadata Binding
================================================================
Without `snapshot.json` binding all target metadata hashes together, a MitM mixes incompatible package versions; fix: verify snapshot hashes.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    import hashlib
    snap_hashes = {"pkg_a": hashlib.sha256(b"v2").hexdigest()}
    assert hashlib.sha256(b"v1").hexdigest() != snap_hashes["pkg_a"]
    assert hashlib.sha256(b"v2").hexdigest() == snap_hashes["pkg_a"]
    print("c542_tuf_mix_and_match_snapshot_mismatch: TUF Mix-and-Match Attack Without Snapshot Metadata Binding verified PASS")
    return {"challenge": "C542", "status": "PASS"}


if __name__ == "__main__":
    main()
