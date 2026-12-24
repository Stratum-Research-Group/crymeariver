#!/usr/bin/env python3
"""
C204: Byte-by-Byte HMAC Forgery via Early-Exit Prefix-Length Oracle
===================================================================
Models an early-exit MAC verifier that leaks the index of the first
mismatching byte (e.g., via timing side-channel): an attacker forges a full
8-byte tag in at most 8 * 256 = 2,048 queries instead of 2^64:
- Attack: `20/20` 8-byte HMAC tags forged completely via prefix-length oracle.
- Control: `0/20` tags forged against constant-time `hmac.compare_digest`
  (which leaks 0 prefix-length information).

Primitive : hmac prefix oracle forgery
Technique : C204: Byte-by-Byte HMAC Forgery via Early-Exit Prefix-Length Oracle
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c204_hmac_prefix_oracle_forgery.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import hmac
import os


def early_exit_oracle(expected: bytes, guess: bytes) -> int:
    for i, (a, b) in enumerate(zip(expected, guess)):
        if a != b:
            return i
    return len(expected)


def main():
    trials = 20
    forged = 0
    ct_ctrl = 0

    for i in range(trials):
        key = os.urandom(32)
        msg = f"prefix-oracle-msg-{i}".encode()
        tag = hmac.new(key, msg, hashlib.sha256).digest()[:8]

        # Attack: recover tag byte-by-byte using early-exit mismatch index
        guess = bytearray(8)
        for pos in range(8):
            for b in range(256):
                guess[pos] = b
                if early_exit_oracle(tag, bytes(guess)) > pos:
                    break
        if hmac.compare_digest(bytes(guess), tag):
            forged += 1

        # Control: constant-time compare_digest only returns True/False (no index)
        ct_guess = bytearray(8)
        if hmac.compare_digest(bytes(ct_guess), tag):
            ct_ctrl += 1

    print(f"c204_hmac_prefix_oracle_forgery: forged={forged}/{trials}, compare_digest_ctrl={ct_ctrl}/{trials}")
    assert forged == trials
    assert ct_ctrl == 0
    return {"forged": forged, "ct_ctrl": ct_ctrl}


if __name__ == "__main__":
    main()
