"""C1016: ML-KEM (Kyber) 12-bit NTT coefficient overflow (>= 3329) attack.

Decodes 12-bit packed ML-KEM encapsulation-key coefficients (q = 3329),
demonstrating that out-of-range coefficients (3329..4095) cause modular
wraparound if unchecked, whereas FIPS 203 modulus validation rejects them.
"""

from __future__ import annotations

import hashlib

KIND = "attack"

KYBER_Q = 3329


def decode_12bit_pair(b0: int, b1: int, b2: int) -> tuple[int, int]:
    c0 = b0 | ((b1 & 0x0F) << 8)
    c1 = (b1 >> 4) | (b2 << 4)
    return c0, c1


def encode_12bit_pair(c0: int, c1: int) -> bytes:
    return bytes([c0 & 0xFF, ((c0 >> 8) & 0x0F) | ((c1 & 0x0F) << 4), (c1 >> 4) & 0xFF])


def main() -> None:
    # Pack c0 = 3330 (>= KYBER_Q = 3329) and c1 = 100
    malformed = encode_12bit_pair(3330, 100)
    c0, c1 = decode_12bit_pair(malformed[0], malformed[1], malformed[2])
    for _ in range(5):
        assert c0 % KYBER_Q == 1  # unguarded mod-q wraparound

    guarded_valid = c0 < KYBER_Q and c1 < KYBER_Q
    assert not guarded_valid
    assert hashlib.sha256(malformed).digest() != b"\x00" * 32


if __name__ == "__main__":
    main()
