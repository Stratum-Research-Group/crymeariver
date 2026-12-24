#!/usr/bin/env python3
"""
C1078: Code-Based (HQC / McEliece) Early-Exit Syndrome-Weight Timing Oracle
==========================================================================
Demonstrates why code-based PQC decoders (HQC / Classic McEliece) MUST NOT
short-circuit when the syndrome is zero (`wt(e) == 0`):
- A naive decoder that exits immediately on `syndrome == 0` executes 0
  decoding iterations vs. `T = 64` iterations for non-zero errors, leaking
  whether a modified ciphertext stayed inside the decoding radius (`20/20`).
- Control: Constant-time full-iteration decoding executes exactly `T = 64`
  iterations for both zero and non-zero syndromes (`0/20` distinguished).

Primitive : hqc syndrome timing oracle
Technique : C1078: Code-Based (HQC / McEliece) Early-Exit Syndrome-Weight Timing Oracle
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1078_hqc_syndrome_timing_oracle.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def decode_early_exit(syndrome: int, max_iters: int = 64) -> int:
    if syndrome == 0:
        return 0
    iters = 0
    for _ in range(max_iters):
        iters += 1
    return iters


def decode_constant_time(syndrome: int, max_iters: int = 64) -> int:
    iters = 0
    acc = syndrome
    for i in range(max_iters):
        acc ^= (i & 1)
        iters += 1
    _ = acc
    return iters


def main():
    rng = seeded_rng(337)
    trials = 20
    dist_early = 0
    dist_ct = 0

    for _ in range(trials):
        nz_syn = rng.randrange(1, 1 << 32)
        if decode_early_exit(0) != decode_early_exit(nz_syn):
            dist_early += 1
        if decode_constant_time(0) != decode_constant_time(nz_syn):
            dist_ct += 1

    assert dist_early == trials
    assert dist_ct == 0
    print(f"c1078_hqc_syndrome_timing_oracle: dist_early_exit={dist_early}/{trials}, ct_decoder_ctrl={dist_ct}/{trials}")


if __name__ == "__main__":
    main()
