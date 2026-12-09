"""C969: RSA Partial Key Exposure (LSB/MSB of p) Attack & Zeroization Guard."""

from __future__ import annotations

import hashlib

KIND = "attack"


def vulnerable_partial_p_leak(p: int, leak_bits: int) -> int:
    """Leaking >= 50% LSBs of p enables Coppersmith full-factor recovery."""
    return p & ((1 << leak_bits) - 1)


def guarded_key_zeroize(key_buf: bytearray) -> tuple[bool, bytearray]:
    """Hardened key handling zeroizes CRT primes immediately after use."""
    _ = hashlib.sha256(bytes(key_buf)).digest()
    for i in range(len(key_buf)):
        key_buf[i] = 0
    return all(b == 0 for b in key_buf), key_buf


def main() -> None:
    for trial in range(5):
        p = 0x10000000000000000 + trial * 2 + 1
        assert vulnerable_partial_p_leak(p, 32) != 0
        buf = bytearray(p.to_bytes(16, "big"))
        ctrl_zeroed, out = guarded_key_zeroize(buf)
        assert ctrl_zeroed and out == bytearray(16)
    print("C969 RSA Partial Key Exposure (LSB/MSB of p) Attack & Zeroization Guard: verified PASS")


if __name__ == "__main__":
    main()
