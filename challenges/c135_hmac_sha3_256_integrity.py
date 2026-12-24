#!/usr/bin/env python3
"""
C135: HMAC-SHA3-256 Message Authentication & Tamper Rejection
=============================================================
Verifies HMAC-SHA3-256:
- `20/20` valid 32-byte tags verify cleanly.
- `0/20` 1-bit tampered messages match.
- `0/20` 1-bit tampered tags match.

Primitive : hmac sha3 256 integrity
Technique : C135: HMAC-SHA3-256 Message Authentication & Tamper Rejection
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c135_hmac_sha3_256_integrity.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import hmac
import os


def main():
    trials = 20
    valid_ok = 0
    msg_bypass = 0
    tag_bypass = 0

    for i in range(trials):
        key = os.urandom(32)
        msg = f"hmac-sha3-msg-{i:02d}".encode()
        tag = hmac.new(key, msg, hashlib.sha3_256).digest()
        assert len(tag) == 32

        if hmac.compare_digest(tag, hmac.new(key, msg, hashlib.sha3_256).digest()):
            valid_ok += 1

        bad_msg = bytes([msg[0] ^ 0x01]) + msg[1:]
        if hmac.compare_digest(tag, hmac.new(key, bad_msg, hashlib.sha3_256).digest()):
            msg_bypass += 1

        bad_tag = bytes([tag[0] ^ 0x01]) + tag[1:]
        if hmac.compare_digest(bad_tag, tag):
            tag_bypass += 1

    print(
        f"c135_hmac_sha3_256_integrity: valid={valid_ok}/{trials} (32B), "
        f"msg_bypass={msg_bypass}/{trials}, tag_bypass={tag_bypass}/{trials}"
    )
    assert valid_ok == trials
    assert msg_bypass == 0
    assert tag_bypass == 0
    return {"valid_ok": valid_ok, "msg_bypass": msg_bypass, "tag_bypass": tag_bypass}


if __name__ == "__main__":
    main()
