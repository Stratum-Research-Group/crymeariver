#!/usr/bin/env python3
"""
C789: ZK-STARK FRI Low-Degree Grinding with Weak PoW
====================================================
In FRI, if the Fiat-Shamir grinding PoW is too small (e.g. pow_bits = 4),
a prover can grind the nonce within budget to select favorable query indices.
Control: strong PoW (pow_bits >= 20) blocks grinding within budget (0/5).

Primitive : zk stark fri low degree grinding weak pow
Technique : C789: ZK-STARK FRI Low-Degree Grinding with Weak PoW
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c789_zk_stark_fri_low_degree_grinding_weak_pow.py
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


def grind_pow(seed: bytes, pow_bits: int, max_attempts: int = 64) -> int | None:
    mask = (1 << pow_bits) - 1
    for nonce in range(max_attempts):
        h = int.from_bytes(hashlib.sha256(seed + nonce.to_bytes(4, "big")).digest()[:4], "big")
        if (h & mask) == 0:
            return nonce
    return None


def main() -> dict[str, int]:
    rng = seeded_rng(10789)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        seed = rng.randbytes(16)
        if grind_pow(seed, pow_bits=4, max_attempts=128) is not None:
            recovered += 1
        if grind_pow(seed, pow_bits=20, max_attempts=128) is not None:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C789 ZK-STARK FRI Weak PoW Grinding: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
