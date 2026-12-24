#!/usr/bin/env python3
"""
C198: 8-Bit Truncated HMAC-SHA512 Blind Forgery vs Full 512-Bit Tag
===================================================================
Demonstrates why truncating HMAC tags to 1 byte (8 bits) enables blind forgery
in <= 256 attempts (`1/1`), whereas full 512-bit HMAC-SHA512 rejects `256/256`
blind guesses (`0/256`).

Primitive : hmac truncation forgery
Technique : C198: 8-Bit Truncated HMAC-SHA512 Blind Forgery vs Full 512-Bit Tag
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c198_hmac_truncation_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac
import os


def main():
    key = os.urandom(32)
    msg = b"forged:admin:action"
    full_tag = hmac.new(key, msg, hashlib.sha512).digest()

    # Vulnerable: 8-bit truncated HMAC tag
    attempts = 0
    forged = False
    for guess in range(256):
        attempts += 1
        if hmac.compare_digest(bytes([guess]), full_tag[:1]):
            forged = True
            break

    # Control: full 512-bit HMAC-SHA512 tag
    full_forgeries = 0
    for _ in range(256):
        if hmac.compare_digest(os.urandom(64), full_tag):
            full_forgeries += 1

    print(
        f"c198_hmac_truncation_forgery: 8bit_forged={int(forged)}/1 "
        f"(attempts={attempts}), 512bit_forged={full_forgeries}/256"
    )
    assert forged is True
    assert 1 <= attempts <= 256
    assert full_forgeries == 0


if __name__ == "__main__":
    main()
