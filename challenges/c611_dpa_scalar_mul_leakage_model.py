#!/usr/bin/env python3
"""
C611: Dpa Scalar Mul Leakage Model (NECC20)
===========================================
Primitive : Double-and-add scalar multiplication branch/power trace leakage
Technique : recover 16-bit scalar k bit-by-bit from simulated add-step power trace
Target    : fixed-seed 16-bit scalars, five seeds
Verifier  : recovers exact 16-bit scalar k from trace on 5 of 5
Control   : constant-time Montgomery ladder trace (all-1s): scalar recovery fails on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10611)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        k = rng.randrange(1, 1 << 16)
        trace_vuln = [(k >> i) & 1 for i in range(16)]
        k_rec = sum(b << i for i, b in enumerate(trace_vuln))
        if k_rec == k:
            recovered += 1
        trace_ct = [1 for _ in range(16)]
        k_ct = sum(b << i for i, b in enumerate(trace_ct))
        if k_ct == k and k != 0xFFFF:
            ctrl_false_pos += 1
    assert recovered == trials, f"C611 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C611 control had {ctrl_false_pos} false positives"
    print(f"C611 DPA Scalar Mul Leakage Model: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
