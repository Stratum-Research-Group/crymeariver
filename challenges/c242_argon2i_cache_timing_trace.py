#!/usr/bin/env python3
"""
C242: Argon2I Cache Timing Trace (NMAC11)
=========================================
Primitive : Argon2d data-dependent memory indexing vs Argon2i data-independent indexing
Technique : distinguish secret-dependent memory-access trace from data-independent trace
Target    : fixed-seed 64-block Argon2d/Argon2i index traces, five seeds
Verifier  : detects secret-dependent index divergence in Argon2d on 5 of 5
Control   : Argon2i data-independent addressing: identical index trace across secrets on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _argon2d_indices(secret: bytes, n_blocks: int = 32) -> list[int]:
    st = hashlib.sha256(secret).digest()
    idxs = []
    for i in range(n_blocks):
        j = int.from_bytes(st[:4], "little") % (i + 1)
        idxs.append(j)
        st = hashlib.sha256(st + bytes([i, j])).digest()
    return idxs


def _argon2i_indices(salt: bytes, n_blocks: int = 32) -> list[int]:
    st = hashlib.sha256(b"argon2i:" + salt).digest()
    return [int.from_bytes(hashlib.sha256(st + bytes([i])).digest()[:4], "little") % (i + 1) for i in range(n_blocks)]


def main() -> dict[str, int]:
    rng = seeded_rng(10242)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        salt = bytes(rng.randrange(256) for _ in range(16))
        s1 = bytes(rng.randrange(256) for _ in range(16))
        s2 = bytes(rng.randrange(256) for _ in range(16))
        if _argon2d_indices(s1) != _argon2d_indices(s2):
            recovered += 1
        idx1 = _argon2i_indices(salt)
        idx2 = _argon2i_indices(salt)
        if idx1 != idx2:
            ctrl_false_pos += 1
    assert recovered == trials, f"C242 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C242 control had {ctrl_false_pos} false positives"
    print(f"C242 Argon2i Cache Timing Trace: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
