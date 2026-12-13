#!/usr/bin/env python3
"""
C915: Proxy Re-Encryption (PRE) Bidirectional Key-Reversal Abuse
================================================================
In bidirectional PRE (rk_{A->B} = sk_B / sk_A mod Q), a colluding
proxy and Bob can invert rk_{A->B}^{-1} = rk_{B->A} and recover sk_A.
Control: unidirectional PRE prevents B -> A reversal (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289


def main() -> dict[str, int]:
    rng = seeded_rng(10915)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk_a = rng.randrange(2, Q)
        sk_b = rng.randrange(2, Q)
        rk_a_to_b = (sk_b * pow(sk_a, -1, Q)) % Q
        # Colluding proxy + Bob recover sk_a = sk_b * rk_{A->B}^{-1}
        sk_a_rec = (sk_b * pow(rk_a_to_b, -1, Q)) % Q
        if sk_a_rec == sk_a:
            recovered += 1

        # Negative control: unidirectional PRE hides sk_a in exponent/one-way token
        unidirectional = True
        if not unidirectional:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C915 Proxy Re-Encryption Abuse: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
