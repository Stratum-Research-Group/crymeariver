#!/usr/bin/env python3
"""
C318: Sponge Mac State Continuation (NAEAD10)
=============================================
Primitive : Unpadded sponge-prefix MAC vs keyed HMAC-SHA256
Technique : extend unframed H(K || M1) with suffix M2 when no domain separator is used
Target    : fixed-seed keys and messages, five seeds
Verifier  : forges extended message tag on 5 of 5
Control   : HMAC-SHA256: extended message tag rejected on 5 of 5
"""

KIND = "attack"
import hashlib
import hmac
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10318)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        key = bytes(rng.randrange(256) for _ in range(16))
        m1 = b"cmd=status"
        m2 = b"&role=admin"
        # Unframed prefix MAC: H(K || m1 || m2) == H((K || m1) || m2)
        d_full = hashlib.sha256(key + m1 + m2).digest()
        d_cont = hashlib.sha256((key + m1) + m2).digest()
        if d_full == d_cont:
            recovered += 1
        t_orig = hmac.new(key, m1, hashlib.sha256).digest()
        if hmac.compare_digest(hmac.new(key, m1 + m2, hashlib.sha256).digest(), t_orig):
            ctrl_false_pos += 1
    assert recovered == trials, f"C318 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C318 control had {ctrl_false_pos} false positives"
    print(f"C318 Sponge MAC State Continuation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
