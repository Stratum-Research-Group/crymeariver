#!/usr/bin/env python3
"""C472 [MODEL]: NTRU Prime Re-Encryption Round-Trip Check."""

KIND = "model"

import hmac


def ntru_prime_decaps_ct(ct: bytes, reenc_ct: bytes, ss_ok: bytes, ss_rej: bytes) -> bytes:
    return ss_ok if hmac.compare_digest(ct, reenc_ct) else ss_rej


def main():
    assert ntru_prime_decaps_ct(b"c1", b"c1", b"S" * 32, b"R" * 32) == b"S" * 32
    assert ntru_prime_decaps_ct(b"c2", b"c1", b"S" * 32, b"R" * 32) == b"R" * 32
    assert ntru_prime_decaps_ct(b"c2", b"c1", b"S" * 32, b"R" * 32) != b"S" * 32
    print("C472 NTRU Prime Round-Trip: CT re-encryption verification PASS")


if __name__ == "__main__":
    main()
