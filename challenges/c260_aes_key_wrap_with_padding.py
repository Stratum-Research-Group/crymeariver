#!/usr/bin/env python3
"""
C260: RFC 5649 AES Key Wrap with Padding (Non-Aligned Key Lengths)
==================================================================
Verifies RFC 5649 AES-256 Key Wrap with Padding (`aes_key_wrap_with_padding` /
`aes_key_unwrap_with_padding`) for non-8-byte-aligned key material (lengths
`1..20` bytes):
- `20/20` exact wrap/unwrap round-trips.
- `0/20` 1-bit wrapped-key tamper bypasses (`InvalidUnwrap`).

Primitive : aes key wrap with padding
Technique : C260: RFC 5649 AES Key Wrap with Padding (Non-Aligned Key Lengths)
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c260_aes_key_wrap_with_padding.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import os
from cryptography.hazmat.primitives.keywrap import (
    InvalidUnwrap,
    aes_key_unwrap_with_padding,
    aes_key_wrap_with_padding,
)


def main():
    trials = 20
    valid_ok = 0
    tamper_bypass = 0

    for length in range(1, trials + 1):
        kek = os.urandom(32)
        key_mat = os.urandom(length)
        wrapped = aes_key_wrap_with_padding(kek, key_mat)
        if aes_key_unwrap_with_padding(kek, wrapped) == key_mat:
            valid_ok += 1

        bad = bytes([wrapped[0] ^ 0x01]) + wrapped[1:]
        try:
            aes_key_unwrap_with_padding(kek, bad)
            tamper_bypass += 1
        except InvalidUnwrap:
            pass

    print(
        f"c260_aes_key_wrap_with_padding: valid={valid_ok}/{trials}, "
        f"tamper_bypass={tamper_bypass}/{trials}"
    )
    assert valid_ok == trials
    assert tamper_bypass == 0


if __name__ == "__main__":
    main()
