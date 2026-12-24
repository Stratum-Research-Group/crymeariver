#!/usr/bin/env python3
"""
C703: Quantum Grover Amplitude Amplification O(sqrt(N)) Search
==============================================================
Simulates Grover's phase-oracle + diffusion operator on N = 64 states
for floor(pi/4 * sqrt(N)) = 6 iterations, amplifying the marked state's
measurement probability to > 0.96.
Control: unamplified uniform state (0 iterations) has prob 1/64 <= 0.02 (0/5).

Primitive : quantum grover amplitude amplification sqrt search
Technique : C703: Quantum Grover Amplitude Amplification O(sqrt(N)) Search
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c703_quantum_grover_amplitude_amplification_sqrt_search.py
Control   : unamplified uniform state (0 iterations) has prob 1/64 <= 0.02 (0/5).
"""

from __future__ import annotations

KIND = "attack"

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

N = 64


def grover_prob(target: int, iterations: int) -> float:
    amps = [1.0 / math.sqrt(N)] * N
    for _ in range(iterations):
        amps[target] = -amps[target]
        mean = sum(amps) / N
        amps = [2.0 * mean - a for a in amps]
    return amps[target] ** 2


def main() -> dict[str, int]:
    rng = seeded_rng(10703)
    iters = int((math.pi / 4.0) * math.sqrt(N))
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        target = rng.randrange(0, N)
        if grover_prob(target, iters) > 0.95:
            recovered += 1
        if grover_prob(target, 0) > 0.95:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C703 Quantum Grover Amplitude Amplification: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
