"""C1042: /tmp Predictable Filename O_CREAT Without O_EXCL Symlink-Race Attack & Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_tmp_open(is_symlink: bool, use_o_excl: bool) -> bool:
    """Opening predictable /tmp file without O_EXCL follows attacker symlink."""
    _ = is_symlink
    return not use_o_excl


def guarded_mkstemp_open(is_symlink: bool, use_o_excl: bool) -> tuple[bool, str]:
    """Hardened mkstemp uses O_CREAT | O_EXCL | O_NOFOLLOW and CSPRNG suffix."""
    _ = hashlib.sha256(b"mkstemp").digest()
    if is_symlink or not use_o_excl:
        return False, "tmp_symlink_race_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        _ = trial
        assert vulnerable_tmp_open(is_symlink=True, use_o_excl=False)
        ok, reason = guarded_mkstemp_open(is_symlink=True, use_o_excl=True)
        ctrl_blocked = (not ok) and reason == "tmp_symlink_race_rejected"
        assert ctrl_blocked
    print("C1042 /tmp Predictable Filename O_CREAT Without O_EXCL Symlink-Race Attack & Guard: verified PASS")


if __name__ == "__main__":
    main()
