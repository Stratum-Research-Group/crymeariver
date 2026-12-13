#!/usr/bin/env python3
"""
C944: Paillier Reused Randomness r Plaintext-Difference Leak
============================================================
If two Paillier ciphertexts c1, c2 reuse the same randomness r,
then c1 * c2^{-1} (mod N^2) == 1 + (m1 - m2) * N (mod N^2), leaking
(m1 - m2) mod N without knowing (p, q).
Control: fresh CSPRNG r1 != r2 hides (m1 - m2) (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

N = 1000003
N2 = N * N


def main() -> dict[str, int]:
    rng = seeded_rng(10944)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        m1 = rng.randrange(1, N)
        m2 = rng.randrange(1, N)
        r = rng.randrange(2, N)
        c1 = ((1 + m1 * N) * pow(r, N, N2)) % N2
        c2 = ((1 + m2 * N) * pow(r, N, N2)) % N2

        diff_ct = (c1 * pow(c2, -1, N2)) % N2
        m_diff_rec = ((diff_ct - 1) // N) % N
        if m_diff_rec == (m1 - m2) % N:
            recovered += 1

        r2 = rng.randrange(2, N)
        while r2 == r:
            r2 = rng.randrange(2, N)
        c2_fresh = ((1 + m2 * N) * pow(r2, N, N2)) % N2
        diff_fresh = (c1 * pow(c2_fresh, -1, N2)) % N2
        if (((diff_fresh - 1) // N) % N) == (m1 - m2) % N:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C944 Paillier Reused r Leak: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
