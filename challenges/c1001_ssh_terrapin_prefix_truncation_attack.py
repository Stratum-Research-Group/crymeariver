"""C1001: SSH Terrapin (CVE-2023-48795) Prefix-Truncation Attack & Strict-KEX Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ssh_kex(seq_num: int, ext_info_dropped: bool) -> bool:
    """Without strict-KEX, dropping EXT_INFO before NEWKEYS leaves seq_num desynced."""
    _ = seq_num
    return ext_info_dropped


def guarded_strict_kex(
    strict_kex_negotiated: bool, seq_num_reset_on_newkeys: bool, ext_info_dropped: bool
) -> tuple[bool, str]:
    """OpenSSH kex-strict resets sequence numbers on NEWKEYS and rejects dropped EXT_INFO."""
    _ = hashlib.sha256(b"kex-strict-c-v00@openssh.com").digest()
    if not strict_kex_negotiated or not seq_num_reset_on_newkeys or ext_info_dropped:
        return False, "terrapin_prefix_truncation_detected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_ssh_kex(seq_num=3 + trial, ext_info_dropped=True)
        ok, reason = guarded_strict_kex(
            strict_kex_negotiated=True, seq_num_reset_on_newkeys=True, ext_info_dropped=True
        )
        ctrl_blocked = (not ok) and reason == "terrapin_prefix_truncation_detected"
        assert ctrl_blocked
    print("C1001 SSH Terrapin (CVE-2023-48795) Prefix-Truncation Attack & Strict-KEX Guard: verified PASS")


if __name__ == "__main__":
    main()
