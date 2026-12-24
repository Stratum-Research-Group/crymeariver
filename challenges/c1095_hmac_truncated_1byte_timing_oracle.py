#!/usr/bin/env python3
"""
C1095: 8-Bit Truncated MAC Online Forgery (1/256 Success)
========================================================
Truncating an HMAC-SHA256 tag to 1 byte (8 bits) allows an online attacker to
forge a valid tag for any arbitrary message in at most 256 queries (expected 128).
Fix: require full >= 128-bit (16-byte) HMAC tags compared in constant time.

Primitive : hmac truncated 1byte timing oracle
Technique : C1095: 8-Bit Truncated MAC Online Forgery (1/256 Success)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1095_hmac_truncated_1byte_timing_oracle.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import hmac


def verify_trunc1(key: bytes, msg: bytes, tag: bytes) -> bool:
    expected = hmac.new(key, msg, hashlib.sha256).digest()[:1]
    return len(tag) == 1 and hmac.compare_digest(expected, tag)


def verify_full128(key: bytes, msg: bytes, tag: bytes) -> bool:
    expected = hmac.new(key, msg, hashlib.sha256).digest()[:16]
    return len(tag) == 16 and hmac.compare_digest(expected, tag)


def main():
    key = hashlib.sha256(b"c515-mac-key").digest()
    target_msg = b"transfer=1000000&to=attacker"

    queries = 0
    forged_tag = None
    for guess in range(256):
        queries += 1
        cand = bytes([guess])
        if verify_trunc1(key, target_msg, cand):
            forged_tag = cand
            break

    assert forged_tag is not None and queries <= 256
    assert verify_trunc1(key, target_msg, forged_tag)
    full128_ctrl_accepted = verify_full128(key, target_msg, forged_tag) or verify_full128(
        key, target_msg, forged_tag + b"\x00" * 15
    )
    assert not full128_ctrl_accepted

    valid_128 = hmac.new(key, target_msg, hashlib.sha256).digest()[:16]
    assert verify_full128(key, target_msg, valid_128)

    print(f"c1095_hmac_truncated_1byte_timing_oracle: forged 8-bit MAC in {queries}/256 queries; 128-bit MAC rejects PASS")
    return {"challenge": "C792", "queries": queries, "status": "PASS"}


if __name__ == "__main__":
    main()
