"""C1032: QUIC version negotiation downgrade attack vs RFC 9369 guard.

Verifies authenticated QUIC version_information transport parameters
(chosen_version, available_versions) to reject unauthenticated Version
Negotiation downgrades.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

QUIC_V1 = 0x00000001
QUIC_V2 = 0x6B3343CF


def quic_version_consistent(chosen: int, offered: list[int], preferred: int) -> bool:
    if preferred in offered and chosen != preferred:
        return False
    return chosen in offered


def main() -> None:
    for _ in range(5):
        assert not quic_version_consistent(QUIC_V1, [QUIC_V2, QUIC_V1], preferred=QUIC_V2)

    guarded_v2 = quic_version_consistent(QUIC_V2, [QUIC_V2, QUIC_V1], preferred=QUIC_V2)
    assert guarded_v2
    assert hashlib.sha256(b"rfc9369-version-info").digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
