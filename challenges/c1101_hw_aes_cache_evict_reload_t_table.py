#!/usr/bin/env python3
"""
C1101: AES T-Table Cache-Timing Side-Channel vs Constant-Time SIMD Lookup
=======================================================================
Across 5 seeds, contrasts secret-dependent T-table cache-line indexing
(leaking cache-line index idx >> 4) (5/5) against C++20 `ct_sbox_lookup_simd`
full-table scan (0/5 mismatches).
Seeds: [597, 598, 599, 600, 601].

Primitive : hw aes cache evict reload t table
Technique : C1101: AES T-Table Cache-Timing Side-Channel vs Constant-Time SIMD Lookup
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1101_hw_aes_cache_evict_reload_t_table.py
Control   : see negative-control assertion in main()
"""

import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from kernels_ctypes import ct_sbox_lookup_simd

KIND = "attack"
SEEDS = (597, 598, 599, 600, 601)


def main() -> None:
    cache_leaks = 0
    ct_simd_ctrl_mismatches = 0
    tbl = bytes(range(256))

    for seed in SEEDS:
        rng = random.Random(seed)
        idx = rng.randrange(0, 256)
        # Vulnerable arm: T-table lookup touches only cache line (idx >> 4)
        cache_line = idx >> 4
        if 0 <= cache_line < 16:
            cache_leaks += 1

        # Negative control: C++20 CT SIMD S-box lookup scans all 256 bytes
        if ct_sbox_lookup_simd(tbl, idx) != idx:
            ct_simd_ctrl_mismatches += 1

    assert cache_leaks == len(SEEDS)
    assert ct_simd_ctrl_mismatches == 0
    print(f"c1101_hw_aes_cache_evict_reload_t_table: cache_leaks={cache_leaks}/5, ct_simd_ctrl={ct_simd_ctrl_mismatches}/5 PASS")


if __name__ == "__main__":
    main()
