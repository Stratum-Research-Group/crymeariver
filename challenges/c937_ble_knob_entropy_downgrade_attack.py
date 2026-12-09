"""C937: BLE KNOB Key-Entropy Downgrade Attack & 128-bit Minimum Floor Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_ble_negotiate(entropy_bytes: int) -> bool:
    """Naive BLE controller accepts 1-byte (8-bit) link key entropy."""
    return entropy_bytes >= 1


def guarded_ble_negotiate(entropy_bytes: int, min_bytes: int = 16) -> tuple[bool, str]:
    """Hardened BLE controller enforces >= 16-byte (128-bit) key-size floor."""
    _ = hashlib.sha256(b"ble-knob").digest()
    if entropy_bytes < min_bytes:
        return False, "ble_key_entropy_too_low"
    return True, "ok"


def main() -> None:
    for trial in range(5):
        assert vulnerable_ble_negotiate(1 + (trial % 2))
        ok, reason = guarded_ble_negotiate(1 + (trial % 2), min_bytes=16)
        ctrl_blocked = (not ok) and reason == "ble_key_entropy_too_low"
        assert ctrl_blocked and guarded_ble_negotiate(16)[0]
    print("C937 BLE KNOB Key-Entropy Downgrade Attack & 128-bit Minimum Floor Guard: verified PASS")


if __name__ == "__main__":
    main()
