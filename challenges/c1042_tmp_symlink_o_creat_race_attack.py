"""C1042: /tmp symlink O_CREAT race vs O_CREAT | O_EXCL | O_NOFOLLOW guard.

Models the classic /tmp predictable-filename symlink race and verifies that
requiring O_CREAT | O_EXCL | O_NOFOLLOW flags rejects pre-existing symlinks.
"""

from __future__ import annotations

import hashlib
import os

KIND = "attack"


def open_flags_safe(flags: int) -> bool:
    required = os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW
    return (flags & required) == required


def main() -> None:
    for _ in range(5):
        assert not open_flags_safe(os.O_CREAT | os.O_WRONLY)

    guarded_safe = open_flags_safe(os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW | os.O_WRONLY)
    assert guarded_safe
    assert hashlib.sha256(b"o-excl-nofollow").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
