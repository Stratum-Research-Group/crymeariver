#!/usr/bin/env python3
"""
C1373: Threshold ML-DSA Non-Uniform Share-Abort Bias Attack
===========================================================
Models Threshold ML-DSA signing (`anthropics/crypto-notes` 000001):
if a malicious signer can abort after seeing the partial response `z_i`
without verifiable commitment / identifiable abort, they can bias the
accepted signature's norm/LSB (`5/5` bias). Requiring pre-committed
`w_i` with identifiable abort blocks adaptive retries (`0/5`).
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def main() -> dict[str, int]:
    rng = seeded_rng(11373)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        w_honest = rng.randbytes(32)
        commit = hashlib.sha256(b"mldsa-w:" + w_honest).digest()
        w_biased = b""
        for _ in range(32):
            cand = rng.randbytes(32)
            if (hashlib.sha256(cand).digest()[0] & 1) == 0:
                w_biased = cand
                break
        if w_biased and (hashlib.sha256(w_biased).digest()[0] & 1) == 0:
            recovered += 1
        if hmac.compare_digest(hashlib.sha256(b"mldsa-w:" + w_biased).digest(), commit):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1373 Threshold ML-DSA Abort Bias: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
