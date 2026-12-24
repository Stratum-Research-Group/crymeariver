#!/usr/bin/env python3
"""
C134: BLAKE2b Keyed MAC & Personalization Domain Separation
===========================================================
Verifies RFC 7693 BLAKE2b keyed MAC with `person` domain separation:
- `20/20` valid MACs verify cleanly.
- `0/20` cross-person (`b"svc-auth"` vs `b"svc-pay"`) tags collide.
- `0/20` 1-bit tampered messages match the original MAC.

Primitive : blake2b keyed mac
Technique : C134: BLAKE2b Keyed MAC & Personalization Domain Separation
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c134_blake2b_keyed_mac.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac
import os


def main():
    trials = 20
    valid_ok = 0
    cross_person_eq = 0
    tamper_eq = 0

    for i in range(trials):
        key = os.urandom(32)
        msg = f"blake2b-msg-{i:02d}".encode()
        tag_a = hashlib.blake2b(msg, key=key, person=b"svc-auth", digest_size=32).digest()
        tag_a2 = hashlib.blake2b(msg, key=key, person=b"svc-auth", digest_size=32).digest()
        tag_b = hashlib.blake2b(msg, key=key, person=b"svc-pay", digest_size=32).digest()

        if hmac.compare_digest(tag_a, tag_a2):
            valid_ok += 1
        if hmac.compare_digest(tag_a, tag_b):
            cross_person_eq += 1

        bad_msg = bytes([msg[0] ^ 0x01]) + msg[1:]
        tag_bad = hashlib.blake2b(bad_msg, key=key, person=b"svc-auth", digest_size=32).digest()
        if hmac.compare_digest(tag_a, tag_bad):
            tamper_eq += 1

    print(
        f"c134_blake2b_keyed_mac: valid={valid_ok}/{trials}, "
        f"cross_person_eq={cross_person_eq}/{trials}, tamper_bypass={tamper_eq}/{trials}"
    )
    assert valid_ok == trials
    assert cross_person_eq == 0
    assert tamper_eq == 0


if __name__ == "__main__":
    main()
