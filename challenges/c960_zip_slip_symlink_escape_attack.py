"""C960: ZIP Slip / Symlink-Extraction Path-Traversal Attack & Guard."""

from __future__ import annotations

import hashlib
import os

KIND = "attack"


def vulnerable_zip_extract(dest_dir: str, entry_name: str) -> str:
    """Naive os.path.join allows ../../etc/cron.d/pwn to escape dest_dir."""
    return os.path.join(dest_dir, entry_name)


def guarded_zip_extract(dest_dir: str, entry_name: str) -> tuple[bool, str]:
    """Hardened extractor resolves realpath and verifies commonpath == dest_dir."""
    _ = hashlib.sha256(entry_name.encode()).digest()
    real_dest = os.path.realpath(dest_dir)
    real_target = os.path.realpath(os.path.join(real_dest, entry_name))
    if os.path.commonpath([real_dest, real_target]) != real_dest:
        return False, "zip_slip_escape_rejected"
    return True, "ok"


def main() -> None:
    dest = "/tmp/extract_root"
    for trial in range(5):
        evil_entry = f"../../etc/cron.d/pwn_{trial}"
        assert ".." in vulnerable_zip_extract(dest, evil_entry)
        ok, reason = guarded_zip_extract(dest, evil_entry)
        ctrl_blocked = (not ok) and reason == "zip_slip_escape_rejected"
        assert ctrl_blocked
    print("C960 ZIP Slip / Symlink-Extraction Path-Traversal Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
