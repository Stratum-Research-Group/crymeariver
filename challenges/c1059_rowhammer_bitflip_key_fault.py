#!/usr/bin/env python3
"""C1059 [MODEL]: Rowhammer Bit-Flip Fault on Key Schedule (CRC/MAC Integrity)."""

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
    print("C1059 Rowhammer Bit-Flip: key-schedule integrity tag rejects flip PASS")


if __name__ == "__main__":
    main()
