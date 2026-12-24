#!/usr/bin/env python3
"""
C258: RFC 3394 AES Key Wrap Integrity & Tamper Rejection
========================================================
Verifies RFC 3394 AES-256 Key Wrap (`aes_key_wrap` / `aes_key_unwrap`):
- `20/20` 256-bit DEKs wrap to 40 bytes and unwrap identically.
- `0/20` 1-bit tampered wrapped keys pass integrity verification (`InvalidUnwrap`).

Primitive : aes key wrap rfc3394
Technique : C258: RFC 3394 AES Key Wrap Integrity & Tamper Rejection
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c258_aes_key_wrap_rfc3394.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import os
from cryptography.hazmat.primitives.keywrap import InvalidUnwrap, aes_key_unwrap, aes_key_wrap


def main():
    trials = 20
    valid_ok = 0
    tamper_bypass = 0

    for _ in range(trials):
        kek = os.urandom(32)
        dek = os.urandom(32)
        wrapped = aes_key_wrap(kek, dek)
        assert len(wrapped) == 40
        if aes_key_unwrap(kek, wrapped) == dek:
            valid_ok += 1

        bad_wrapped = bytes([wrapped[0] ^ 0x01]) + wrapped[1:]
        try:
            aes_key_unwrap(kek, bad_wrapped)
            tamper_bypass += 1
        except InvalidUnwrap:
            pass

    print(
        f"c258_aes_key_wrap_rfc3394: valid={valid_ok}/{trials} (40B), "
        f"tamper_bypass={tamper_bypass}/{trials}"
    )
    assert valid_ok == trials
    assert tamper_bypass == 0


if __name__ == "__main__":
    main()
