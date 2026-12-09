#!/usr/bin/env python3
"""C719: FrodoKEM Decryption-Failure Key-Recovery Oracle Guard."""

import hmac


def frodo_decaps_ct(ct: bytes, valid_ct: bytes, ss_real: bytes, ss_rand: bytes) -> bytes:
    return ss_real if hmac.compare_digest(ct, valid_ct) else ss_rand


def main():
    assert frodo_decaps_ct(b"ok", b"ok", b"R" * 16, b"F" * 16) == b"R" * 16
    assert frodo_decaps_ct(b"no", b"ok", b"R" * 16, b"F" * 16) == b"F" * 16
    assert frodo_decaps_ct(b"no", b"ok", b"R" * 16, b"F" * 16) != b"R" * 16
    print("C719 FrodoKEM Decryption Failure: CT implicit rejection PASS")


if __name__ == "__main__":
    main()
