#!/usr/bin/env python3
"""C1369 [MODEL]: Rowhammer Bit-Flip Fault on Key Schedule (CRC/MAC Integrity).

Primitive : rowhammer bitflip key fault
Technique : C1369 [MODEL]: Rowhammer Bit-Flip Fault on Key Schedule (CRC/MAC Integrity).
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1369_rowhammer_bitflip_key_fault.py
Control   : see negative-control assertion in main()
"""

KIND = "model"

import hashlib


def verify_key_integrity(key: bytes, tag: bytes) -> bool:
    return hashlib.sha256(key).digest()[:8] == tag


def main():
    key = b"\x55" * 32
    tag = hashlib.sha256(key).digest()[:8]
    flipped = bytearray(key)
    flipped[0] ^= 0x01
    assert verify_key_integrity(key, tag)
    assert not verify_key_integrity(bytes(flipped), tag)
    print("C1369 Rowhammer Bit-Flip: key-schedule integrity tag rejects flip PASS")


if __name__ == "__main__":
    main()
