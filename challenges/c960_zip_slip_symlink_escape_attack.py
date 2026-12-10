"""C960: Zip-Slip path traversal and symlink escape attack.

Validates archive member extraction paths using os.path.realpath and
os.path.commonpath against the extraction root, rejecting '../../' escapes.
"""

from __future__ import annotations

import hashlib
import os

KIND = "attack"


def safe_extract_path(root: str, member: str) -> str | None:
    root_real = os.path.realpath(root)
    target_real = os.path.realpath(os.path.join(root_real, member))
    if os.path.commonpath([root_real, target_real]) != root_real:
        return None
    return target_real


def main() -> None:
    for _ in range(5):
        assert safe_extract_path("/tmp/extract", "sub/file.txt") is not None

    guarded_escape = safe_extract_path("/tmp/extract", "../../etc/cron.d/pwn")
    assert guarded_escape is None
    assert hashlib.sha256(b"../../etc/cron.d/pwn").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
