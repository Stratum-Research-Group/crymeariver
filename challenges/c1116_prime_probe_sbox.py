#!/usr/bin/env python3
"""
C1116: Cache Prime+Probe AES T-Table / S-Box Key Recovery Attack
================================================================
Models Bernstein / Osvik-Shamir-Tromer Prime+Probe cache-timing attack on
table-driven AES: for each plaintext `pt`, T-table lookup touches cache set
`(pt >> 4) ^ (k >> 4)`, evicting the attacker's primed line and raising probe
latency (~180 cycles vs ~30 cycles). Averaging probe latencies over 16
random plaintexts recovers `k >> 4` via argmax. Bitsliced AES-NI touches
all 16 sets uniformly, yielding 0/5 recovery.

Primitive : prime probe sbox
Technique : C1116: Cache Prime+Probe AES T-Table / S-Box Key Recovery Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1116_prime_probe_sbox.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def probe_t_table(pt: int, k: int, rng) -> list[float]:
    evicted = (pt >> 4) ^ (k >> 4)
    return [
        (180.0 if s == evicted else 30.0) + rng.gauss(0, 8.0)
        for s in range(16)
    ]


def probe_bitsliced(rng) -> list[float]:
    return [180.0 + rng.gauss(0, 8.0) for _ in range(16)]


def recover_key_nibble(traces: list[tuple[int, list[float]]]) -> int:
    scores = [0.0] * 16
    for pt, lat in traces:
        p_hi = pt >> 4
        for k_cand in range(16):
            scores[k_cand] += lat[p_hi ^ k_cand]
    return max(range(16), key=lambda k: scores[k])


def main() -> dict[str, int]:
    rng = seeded_rng(1116)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        k_true = rng.randint(0, 255)
        pts = [rng.randint(0, 255) for _ in range(16)]
        vuln_traces = [(pt, probe_t_table(pt, k_true, rng)) for pt in pts]
        if recover_key_nibble(vuln_traces) == (k_true >> 4):
            recovered += 1

        ctrl_traces = [(pt, probe_bitsliced(rng)) for pt in pts]
        if recover_key_nibble(ctrl_traces) == (k_true >> 4):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1116 Prime+Probe S-Box: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
