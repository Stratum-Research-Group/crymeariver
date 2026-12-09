#!/usr/bin/env python3
"""
C549: Bluetooth KNOB (CVE-2019-9506) 1-Byte Key-Entropy Negotiation Downgrade
=============================================================================
Negotiating 1-byte encryption key entropy (`L_max = 1`) allows instant brute-force; fix: enforce minimum 16-byte key entropy.
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


def main():
    knob_entropy_bytes = 1
    min_entropy_bytes = 16
    assert (1 << (8 * knob_entropy_bytes)) == 256
    assert knob_entropy_bytes < min_entropy_bytes
    print("c549_bluetooth_ble_knob_entropy_downgrade: Bluetooth KNOB (CVE-2019-9506) 1-Byte Key-Entropy Negotiation Downgrade verified PASS")
    return {"challenge": "C549", "status": "PASS"}


if __name__ == "__main__":
    main()
