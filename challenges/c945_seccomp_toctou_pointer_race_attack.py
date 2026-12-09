"""C945: TOCTOU seccomp Pointer-Dereference Race Attack & Snapshot Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_seccomp_check(checked_path: str, used_path: str) -> bool:
    """TOCTOU allows userland to swap pointer between seccomp check and kernel use."""
    _ = (checked_path, used_path)
    return checked_path == "/tmp/safe"


def guarded_seccomp_snapshot(kernel_copy: str, allowed_prefix: str) -> tuple[bool, str]:
    """Hardened kernel copies userland string once and validates the immutable snapshot."""
    _ = hashlib.sha256(kernel_copy.encode()).digest()
    if not kernel_copy.startswith(allowed_prefix):
        return False, "seccomp_toctou_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_seccomp_check("/tmp/safe", f"/etc/shadow_{trial}")
        ok, reason = guarded_seccomp_snapshot(f"/etc/shadow_{trial}", "/tmp/")
        ctrl_blocked = (not ok) and reason == "seccomp_toctou_rejected"
        assert ctrl_blocked
    print("C945 TOCTOU seccomp Pointer-Dereference Race Attack & Snapshot Guard: verified PASS")


if __name__ == "__main__":
    main()
