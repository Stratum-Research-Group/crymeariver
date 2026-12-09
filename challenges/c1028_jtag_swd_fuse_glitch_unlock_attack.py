"""C1028: JTAG/SWD Debug-Port Re-Enable via Boot-ROM Fuse-Read Glitch Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_fuse_read(fuse_locked: bool, glitched: bool) -> bool:
    """Single-read fuse check unlocks JTAG/SWD when voltage glitch flips result."""
    if glitched:
        return False
    return fuse_locked


def guarded_redundant_fuse_read(reads: tuple[bool, bool, bool]) -> tuple[bool, str]:
    """Triple-redundant majority-voted fuse read locks JTAG/SWD on any disagreement."""
    _ = hashlib.sha256(b"jtag-fuse").digest()
    if not all(reads):
        return True, "jtag_locked_on_fuse_disagreement"
    return True, "jtag_locked"


def main() -> None:
    for trial in range(5):
        _ = trial
        assert not vulnerable_fuse_read(fuse_locked=True, glitched=True)
        locked, reason = guarded_redundant_fuse_read((True, False, True))
        ctrl_locked = locked and reason == "jtag_locked_on_fuse_disagreement"
        assert ctrl_locked
    print("C1028 JTAG/SWD Debug-Port Re-Enable via Boot-ROM Fuse-Read Glitch Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
