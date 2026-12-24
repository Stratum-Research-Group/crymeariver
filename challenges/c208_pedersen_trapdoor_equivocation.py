#!/usr/bin/env python3
"""
C208: Pedersen Commitment Binding Break via Known Discrete-Log Trapdoor
=======================================================================
Demonstrates why Pedersen commitment generators `(g, h)` MUST be chosen via
nothing-up-my-sleeve (NUMS) hash-to-curve so `log_g(h)` is unknown:
- If an attacker knows `alpha = log_g(h)` (`h = g^alpha`), they can open any
  commitment `C = g^m * h^r` to an arbitrary false message `m' != m` by
  computing `r' = (r + (m - m') * alpha^{-1}) mod q` (`20/20` equivocated).
- Control: Without knowing `log_g(h)` (NUMS generator), guessing `r'` fails
  the commitment opening check (`0/20`).

Primitive : pedersen trapdoor equivocation
Technique : C208: Pedersen Commitment Binding Break via Known Discrete-Log Trapdoor
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c208_pedersen_trapdoor_equivocation.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 4611686018427385619
P = 9223372036854771239
G = 4


def pedersen_commit(h: int, m: int, r: int) -> int:
    return (pow(G, m, P) * pow(h, r, P)) % P


def main():
    rng = seeded_rng(302)
    trials = 20
    equivocated = 0
    nums_ctrl = 0

    for _ in range(trials):
        alpha = rng.randrange(2, Q - 1)
        h = pow(G, alpha, P)
        m = rng.randrange(1, Q - 1)
        r = rng.randrange(1, Q - 1)
        comm = pedersen_commit(h, m, r)

        m_fake = (m + rng.randrange(1, Q - 1)) % Q
        r_fake = (r + (m - m_fake) * pow(alpha, -1, Q)) % Q
        if pedersen_commit(h, m_fake, r_fake) == comm:
            equivocated += 1

        # Control: without alpha, random r_guess fails to open comm to m_fake
        r_guess = rng.randrange(1, Q - 1)
        if pedersen_commit(h, m_fake, r_guess) == comm:
            nums_ctrl += 1

    assert equivocated == trials
    assert nums_ctrl == 0
    print(f"c208_pedersen_trapdoor_equivocation: equivocated={equivocated}/{trials}, nums_ctrl={nums_ctrl}/{trials}")


if __name__ == "__main__":
    main()
