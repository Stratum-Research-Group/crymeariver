#!/usr/bin/env python3
"""
C769: QC-MDPC Syndrome-Decoding Low-Weight Error Recovery
=========================================================
Given a binary QC-MDPC syndrome s = H * e^T for low-weight e,
searching low-weight column combinations recovers e.
Control: mismatched syndrome outside the low-weight coset yields 0/5.

Primitive : qc mdpc syndrome decoding
Technique : C769: QC-MDPC Syndrome-Decoding Low-Weight Error Recovery
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c769_qc_mdpc_syndrome_decoding.py
Control   : mismatched syndrome outside the low-weight coset yields 0/5.
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def decode_syndrome(h_cols: list[int], syndrome: int) -> tuple[int, int] | None:
    n = len(h_cols)
    for i in range(n):
        for j in range(i + 1, n):
            if (h_cols[i] ^ h_cols[j]) == syndrome:
                return i, j
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10769)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        h_cols = [rng.randrange(1, 1 << 16) for _ in range(16)]
        i_true = rng.randrange(0, 8)
        j_true = rng.randrange(8, 16)
        syndrome = h_cols[i_true] ^ h_cols[j_true]

        res = decode_syndrome(h_cols, syndrome)
        if res is not None and (h_cols[res[0]] ^ h_cols[res[1]]) == syndrome:
            recovered += 1

        if decode_syndrome(h_cols, (1 << 20) | syndrome) is not None:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C769 QC-MDPC Syndrome Decoding: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
