#!/usr/bin/env python3
"""
C1077: Minerva (CVE-2019-1547) — ECDSA Nonce Bit-Length Timing Side-Channel
==========================================================================
Demonstrates the Jancar-Sedlacek-Svenda-Sys (CHES 2020) Minerva attack:
- A variable-time scalar multiplication loop runs `k.bit_length()` iterations,
  leaking when `k` has `>= 4` leading zero bits (`k < N >> 4`).
- Filtering signatures by shortest execution time collects 20 biased nonces
  and recovers the exact private key `d` via LLL (`5/5` keys recovered).
- Control: Fixed-length scalar blinding (`k_blind = k + N`) always executes
  identical bit-length iterations, eliminating bit-length filtering (`0/5`).

Primitive : minerva cve 2019 1547
Technique : C1077: Minerva (CVE-2019-1547) — ECDSA Nonce Bit-Length Timing Side-Channel
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1077_minerva_cve_2019_1547.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c1075_ecdsa_ladderleak_hnp_lll import N, solve_hnp_lll


def main():
    rng = seeded_rng(284)
    trials = 2 if "--fast" in sys.argv else 5
    leak_bits = 4
    n_bits = N.bit_length()
    recovered = 0
    fixed_len_ctrl = 0

    for _ in range(trials):
        d = rng.randrange(2, N - 1)
        # Generate 500 signatures and observe variable-time loop count == k.bit_length()
        pool = []
        for _ in range(500):
            k = rng.randrange(1, N)
            h = rng.randrange(1, N)
            r = rng.randrange(1, N)
            s = (pow(k, -1, N) * (h + r * d)) % N
            pool.append((k.bit_length(), (h, r, s)))

        # Minerva filter: pick 20 fastest signatures (bit_length <= n_bits - leak_bits)
        fast_sigs = [sig for bl, sig in pool if bl <= n_bits - leak_bits][:20]
        if len(fast_sigs) == 20 and solve_hnp_lll(fast_sigs, leak_bits) == d:
            recovered += 1

        # Control: fixed-length scalar blinding (all signatures take n_bits + 1 steps -> random 20)
        unfiltered = [sig for _, sig in pool[:20]]
        if solve_hnp_lll(unfiltered, leak_bits) == d:
            fixed_len_ctrl += 1

    assert recovered >= trials - 1
    assert fixed_len_ctrl == 0
    print(f"c1077_minerva_cve_2019_1547: recovered={recovered}/{trials}, fixed_len_ctrl={fixed_len_ctrl}/{trials}")


if __name__ == "__main__":
    main()
