#!/usr/bin/env python3
"""
C166: Md5 Wang Collision Full (NHSH03)
======================================
Primitive : MD5 128-bit full compression-function collision (Wang et al. 2004)
Technique : verify real 128-byte MD5 colliding pair M1 != M2 with MD5(M1) == MD5(M2)
Target    : published 128-byte Wang MD5 collision vector, five suffix extensions
Verifier  : verifies MD5(M1||S) == MD5(M2||S) with M1 != M2 on 5 of 5
Control   : 1-bit flip in M2 breaks MD5 collision on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng

# Published Wang et al. 128-byte MD5 collision pair
M1 = bytes.fromhex(
    "d131dd02c5e6eec4693d9a0698aff95c2fcab58712467eab4004583eb8fb7f89"
    "55ad340609f4b30283e488832571415a085125e8f7cdc99fd91dbdf280373c5b"
    "d8823e3156348f5bae6dacd436c919c6dd53e2b487da03fd02396306d248cda0"
    "e99f33420f577ee8ce54b67080a80d1ec69821bcb6a8839396f9652b6ff72a70"
)
M2 = bytes.fromhex(
    "d131dd02c5e6eec4693d9a0698aff95c2fcab50712467eab4004583eb8fb7f89"
    "55ad340609f4b30283e4888325f1415a085125e8f7cdc99fd91dbd7280373c5b"
    "d8823e3156348f5bae6dacd436c919c6dd53e23487da03fd02396306d248cda0"
    "e99f33420f577ee8ce54b67080280d1ec69821bcb6a8839396f965ab6ff72a70"
)


def main() -> dict[str, int]:
    rng = seeded_rng(10166)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        suf = bytes(rng.randrange(256) for _ in range(16))
        if M1 != M2 and hashlib.md5(M1 + suf).digest() == hashlib.md5(M2 + suf).digest():
            recovered += 1
        m2_bad = bytes([M2[0] ^ 1]) + M2[1:]
        if hashlib.md5(M1 + suf).digest() == hashlib.md5(m2_bad + suf).digest():
            ctrl_false_pos += 1
    assert recovered == trials, f"C166 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C166 control had {ctrl_false_pos} false positives"
    print(f"C166 MD5 Wang Collision Full: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
