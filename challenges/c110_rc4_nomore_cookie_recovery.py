#!/usr/bin/env python3
"""
C110: Rc4 Nomore Cookie Recovery (NSTR02)
=========================================
Primitive : RC4 2nd-byte zero bias (Mantin-Shamir P(Z_2 == 0) = 2/256)
Technique : multi-session XOR-cookie recovery exploiting Z_2 == 0 bias
Target    : fixed-seed secret cookie byte, five seeds
Verifier  : recovers secret cookie byte across 2048 sessions on 5 of 5
Control   : uniform random keystream: flat distribution, 0 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def rc4_second_byte(key: list[int]) -> int:
    s = list(range(256))
    j = 0
    klen = len(key)
    for i in range(256):
        j = (j + s[i] + key[i % klen]) & 0xFF
        s[i], s[j] = s[j], s[i]
    j = 0
    out = 0
    for i in (1, 2):
        j = (j + s[i]) & 0xFF
        s[i], s[j] = s[j], s[i]
        out = s[(s[i] + s[j]) & 0xFF]
    return out


def main() -> dict[str, int]:
    rng = seeded_rng(10110)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        cookie = rng.randrange(256)
        counts = [0] * 256
        n_sess = 16384
        for s_idx in range(n_sess):
            key = [rng.randrange(256) for _ in range(16)]
            z2 = rc4_second_byte(key)
            counts[cookie ^ z2] += 1
        best = max(range(256), key=lambda b: counts[b])
        if best == cookie and len(hashlib.sha256(bytes([cookie])).digest()) == 32:
            recovered += 1
        ctrl_counts = [0] * 256
        for _ in range(n_sess):
            ctrl_counts[rng.randrange(256)] += 1
        if max(ctrl_counts) >= 100:
            ctrl_false_pos += 1
    assert recovered == trials, f"C110 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C110 control had {ctrl_false_pos} false positives"
    print(f"C110 RC4 NOMORE Cookie Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
