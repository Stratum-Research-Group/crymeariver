"""C940: QUIC Unvalidated-Address Amplification Attack & 3x Cap / RETRY Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_quic_send(rx_bytes: int, tx_bytes: int) -> bool:
    """Naive server sends >3x tx_bytes to unvalidated spoofed source IP."""
    return tx_bytes > 3 * rx_bytes


def guarded_quic_send(
    rx_bytes: int, tx_bytes: int, address_validated: bool
) -> tuple[bool, str]:
    """RFC 9000 enforces 3x anti-amplification cap before address validation."""
    _ = hashlib.sha256(b"quic-retry").digest()
    if not address_validated and tx_bytes > 3 * rx_bytes:
        return False, "quic_amplification_cap_exceeded"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        rx = 1200
        tx = 12000 + trial
        assert vulnerable_quic_send(rx, tx)
        ok, reason = guarded_quic_send(rx, tx, address_validated=False)
        ctrl_blocked = (not ok) and reason == "quic_amplification_cap_exceeded"
        assert ctrl_blocked
    print("C940 QUIC Unvalidated-Address Amplification Attack & 3x Cap / RETRY Guard: verified PASS")


if __name__ == "__main__":
    main()
