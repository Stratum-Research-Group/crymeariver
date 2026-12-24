"""C1004: BLE KNOB (Key Negotiation of Bluetooth) entropy downgrade attack.

Demonstrates that negotiating a 1-byte (8-bit) encryption key allows trivial
256-key brute force, whereas enforcing min_key_bytes >= 16 (128-bit) blocks KNOB.

Primitive : ble knob entropy downgrade attack
Technique : C1004: BLE KNOB (Key Negotiation of Bluetooth) entropy downgrade attack.
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1004_ble_knob_entropy_downgrade_attack.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib

KIND = "attack"


def main() -> None:
    target = hashlib.sha256(b"\x2a").digest()
    found = None
    for k in range(256):
        if hashlib.sha256(bytes([k])).digest() == target:
            found = k
            break

    assert found == 0x2A
    negotiated_bytes = 1
    guarded_key_ok = negotiated_bytes >= 16
    assert not guarded_key_ok


if __name__ == "__main__":
    main()
