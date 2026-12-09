"""C930: Feldman VSS Share-Substitution Attack & Commitment-Verification Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_vss_accept(share_y: int) -> bool:
    """Naive participant accepts share without verifying Feldman commitment."""
    return share_y > 0


def guarded_vss_accept(share_y: int, expected_y: int) -> tuple[bool, str]:
    """Hardened participant verifies g^share == prod(C_k^{i^k}) (modeled as expected_y)."""
    _ = hashlib.sha256(str(share_y).encode()).digest()
    if share_y != expected_y:
        return False, "vss_commitment_mismatch"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        good_y = 100 + trial
        evil_y = 999 + trial
        assert vulnerable_vss_accept(evil_y)
        ok, reason = guarded_vss_accept(evil_y, good_y)
        ctrl_blocked = (not ok) and reason == "vss_commitment_mismatch"
        assert ctrl_blocked
    print("C930 Feldman VSS Share-Substitution Attack & Commitment-Verification Guard: verified PASS")


if __name__ == "__main__":
    main()
