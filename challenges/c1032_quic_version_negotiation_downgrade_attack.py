"""C1032: QUIC Version-Negotiation Downgrade Attack & RFC 9368 Version-Info Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_quic_vn(offered_version: int) -> bool:
    """Blindly accepting unauthenticated Version-Negotiation downgrades to legacy draft."""
    return offered_version > 0


def guarded_quic_vn(
    offered_version: int, chosen_version: int, version_info_authenticated: bool
) -> tuple[bool, str]:
    """RFC 9368 verifies chosen_version inside authenticated version_information."""
    _ = hashlib.sha256(f"{offered_version}:{chosen_version}".encode()).digest()
    if not version_info_authenticated or offered_version != chosen_version:
        return False, "quic_version_downgrade_rejected"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        legacy = 0xFF00001D + trial
        assert vulnerable_quic_vn(legacy)
        ok, reason = guarded_quic_vn(legacy, chosen_version=1, version_info_authenticated=False)
        ctrl_blocked = (not ok) and reason == "quic_version_downgrade_rejected"
        assert ctrl_blocked
    print("C1032 QUIC Version-Negotiation Downgrade Attack & RFC 9368 Version-Info Guard: verified PASS")


if __name__ == "__main__":
    main()
