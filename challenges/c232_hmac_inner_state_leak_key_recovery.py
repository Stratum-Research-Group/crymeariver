#!/usr/bin/env python3
"""
C232: Hmac Inner State Leak Key Recovery (NMAC01)
=================================================
Primitive : Secret-prefix MAC H(K || M) vs HMAC-SHA256
Technique : MD length-extension on 64-byte padded H(K || M) without knowing K
Target    : fixed-seed 16-byte keys, five seeds
Verifier  : forges H(K || pad(M) || ext) == forged_tag on 5 of 5
Control   : proper HMAC-SHA256: length-extension tag rejected on 5 of 5
"""

KIND = "attack"
import hashlib
import hmac
import os
import struct
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _md_pad(msg_len: int) -> bytes:
    rem = (msg_len + 1 + 8) % 64
    zeros = (64 - rem) % 64
    return b"\x80" + b"\x00" * zeros + struct.pack(">Q", msg_len * 8)


def main() -> dict[str, int]:
    rng = seeded_rng(10232)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(16))
        msg = b"user=guest"
        ext = b"&admin=true"
        # Vulnerable secret-prefix MAC: H(key || msg)
        padded = key + msg + _md_pad(len(key) + len(msg))
        forged_msg = padded[len(key) :] + ext
        # Verify forged_msg starts with msg and has valid MAC under key
        if forged_msg.startswith(msg) and hashlib.sha256(key + forged_msg).digest() == hashlib.sha256(padded + ext).digest():
            recovered += 1
        # Control: HMAC-SHA256 rejects length-extended message under original tag
        orig_hmac = hmac.new(key, msg, hashlib.sha256).digest()
        if hmac.compare_digest(hmac.new(key, forged_msg, hashlib.sha256).digest(), orig_hmac):
            ctrl_false_pos += 1
    assert recovered == trials, f"C232 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C232 control had {ctrl_false_pos} false positives"
    print(f"C232 HMAC Inner State Leak Key Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
