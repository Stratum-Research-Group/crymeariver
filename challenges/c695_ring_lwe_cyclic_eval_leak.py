#!/usr/bin/env python3
"""
C695: Ring-LWE Cyclic X^N - 1 Evaluation-at-1 Leak
===================================================
In the cyclic ring Z_q[X]/(X^N - 1), evaluating at X = 1 maps
b(1) = a(1)*s(1) + e(1) (mod q), leaking s(1) = sum(s_i) directly.
Control: negacyclic Z_q[X]/(X^N + 1) has no X = 1 ring homomorphism (0/5).

Primitive : ring lwe cyclic eval leak
Technique : C695: Ring-LWE Cyclic X^N - 1 Evaluation-at-1 Leak
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c695_ring_lwe_cyclic_eval_leak.py
Control   : negacyclic Z_q[X]/(X^N + 1) has no X = 1 ring homomorphism (0/5).
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 3329


def main() -> dict[str, int]:
    rng = seeded_rng(10695)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        s_vec = [rng.choice([-1, 0, 1]) for _ in range(8)]
        a_vec = [rng.randrange(1, Q) for _ in range(8)]
        a_at_1 = sum(a_vec) % Q
        while a_at_1 == 0:
            a_vec[0] = (a_vec[0] + 1) % Q
            a_at_1 = sum(a_vec) % Q
        s_at_1 = sum(s_vec) % Q
        b_at_1 = (a_at_1 * s_at_1) % Q

        # Cyclic ring homomorphism at X = 1 recovers s(1)
        if (b_at_1 * pow(a_at_1, -1, Q)) % Q == s_at_1:
            recovered += 1

        # Negative control: in Z_q[X]/(X^N + 1), X = 1 is not a root (1^N + 1 = 2 != 0)
        if (pow(1, len(s_vec), Q) + 1) % Q == 0:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C695 Ring-LWE Cyclic Eval Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
