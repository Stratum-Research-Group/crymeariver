#!/usr/bin/env python3
"""
C259: Standalone Poly1305 One-Time MAC Integrity & Tamper Rejection
===================================================================
Verifies RFC 8439 standalone Poly1305 one-time MAC with fresh 32-byte keys:
- `20/20` valid 16-byte tags verify cleanly.
- `0/20` 1-bit tampered messages pass verification.
- `0/20` 1-bit tampered tags pass verification.

Primitive : poly1305 mac standalone
Technique : C259: Standalone Poly1305 One-Time MAC Integrity & Tamper Rejection
Target    : kind=model, scale=library (local self-contained harness)
Verifier  : main() assertions in c259_poly1305_mac_standalone.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "library"
import os
from cryptography.hazmat.primitives.poly1305 import Poly1305


def main():
    trials = 20
    valid_ok = 0
    msg_tamper_ok = 0
    tag_tamper_ok = 0

    for i in range(trials):
        key = os.urandom(32)
        msg = f"poly1305-msg-{i:02d}".encode()
        tag = Poly1305.generate_tag(key, msg)
        assert len(tag) == 16

        Poly1305.verify_tag(key, msg, tag)
        valid_ok += 1

        bad_msg = bytes([msg[0] ^ 0x01]) + msg[1:]
        try:
            Poly1305.verify_tag(key, bad_msg, tag)
            msg_tamper_ok += 1
        except Exception:
            pass

        bad_tag = bytes([tag[0] ^ 0x01]) + tag[1:]
        try:
            Poly1305.verify_tag(key, msg, bad_tag)
            tag_tamper_ok += 1
        except Exception:
            pass

    print(
        f"c259_poly1305_mac_standalone: valid={valid_ok}/{trials} (16B), "
        f"msg_tamper_bypass={msg_tamper_ok}/{trials}, tag_tamper_bypass={tag_tamper_ok}/{trials}"
    )
    assert valid_ok == trials
    assert msg_tamper_ok == 0
    assert tag_tamper_ok == 0


if __name__ == "__main__":
    main()
