#!/usr/bin/env python3
"""
C797: STARK FRI Weak PoW Grinding Attack
========================================
In FRI, weak Fiat-Shamir PoW (pow_bits = 4) lets a prover grind
the nonce within budget to select favorable query indices.
Control: strong PoW (pow_bits >= 20) blocks grinding within budget (0/5).

Primitive : stark fri grinding
Technique : C797: STARK FRI Weak PoW Grinding Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c797_stark_fri_grinding.py
Control   : strong PoW (pow_bits >= 20) blocks grinding within budget (0/5).
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def grind_pow(seed: bytes, pow_bits: int, max_attempts: int = 128) -> int | None:
    mask = (1 << pow_bits) - 1
    for nonce in range(max_attempts):
        h = int.from_bytes(hashlib.sha256(seed + nonce.to_bytes(4, "big")).digest()[:4], "big")
        if (h & mask) == 0:
            return nonce
    return None


def main() -> dict[str, int]:
    seeds = (10797, 10876)
    trials_per_seed = 5
    trials = trials_per_seed * len(seeds)
    recovered = 0
    ctrl_false_pos = 0

    for seed in seeds:
        rng = seeded_rng(seed)
        for _ in range(trials_per_seed):
            seed_bytes = rng.randbytes(16)
            if grind_pow(seed_bytes, pow_bits=4) is not None:
                recovered += 1
            if grind_pow(seed_bytes, pow_bits=20) is not None:
                ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C797 STARK FRI Grinding: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
