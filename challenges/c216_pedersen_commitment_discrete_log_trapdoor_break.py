#!/usr/bin/env python3
"""
C216: Pedersen Commitment Known-Trapdoor (log_g h) Binding Break
================================================================
Vulnerable behavior:
  A Pedersen commitment `C = g^m * h^r mod P` is computationally binding
  ONLY if `a = dlog_g(h)` is unknown. If the setup party generates
  `h = g^a mod P` with a known trapdoor `a`, they can equivocate (open
  the exact same commitment `C` to ANY arbitrary fake value `m_fake`) by
  computing `r_fake = (r + (m - m_fake) * a^{-1}) mod Q`.

Fix:
  Generate `h` via a verifiable nothing-up-my-sleeve hash-to-group
  construction `h = H_G("PEDERSEN-H-v1")` whose discrete log relative
  to `g` is unknown to every party.

Primitive : pedersen commitment discrete log trapdoor break
Technique : C216: Pedersen Commitment Known-Trapdoor (log_g h) Binding Break
Target    : kind=model, scale=toy (local self-contained harness)
Verifier  : main() assertions in c216_pedersen_commitment_discrete_log_trapdoor_break.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "toy"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4


def pedersen_commit(h: int, m: int, r: int) -> int:
    return (pow(G, m % Q, P) * pow(h, r % Q, P)) % P


def nums_generator(label: bytes) -> int:
    # Nothing-up-my-sleeve quadratic residue (order Q)
    raw = int.from_bytes(hashlib.sha256(label).digest(), "big") % P
    h = pow(raw, 2, P)
    assert h != 1 and pow(h, Q, P) == 1
    return h


def main():
    rng = seeded_rng(474)
    # Vulnerable: setup party knows trapdoor a = dlog_g(h)
    a_trapdoor = rng.randrange(2, Q)
    h_trap = pow(G, a_trapdoor, P)

    m_orig = 100
    r_orig = rng.randrange(2, Q)
    C = pedersen_commit(h_trap, m_orig, r_orig)

    # Attack: equivocate C to m_fake = 999999999
    m_fake = 999999999 % Q
    r_fake = (r_orig + (m_orig - m_fake) * pow(a_trapdoor, -1, Q)) % Q
    assert pedersen_commit(h_trap, m_fake, r_fake) == C

    # Fix: NUMS hash-to-group generator h_nums has unknown discrete log
    h_nums = nums_generator(b"PEDERSEN-NUMS-H-v1")
    C_nums = pedersen_commit(h_nums, m_orig, r_orig)
    assert pedersen_commit(h_nums, m_fake, r_fake) != C_nums

    print("c216_pedersen_commitment_discrete_log_trapdoor_break: known log_g(h) equivocated Pedersen commitment, NUMS hash-to-group fix blocks PASS")
    return {"equivocated_vuln": True, "nums_safe": True}


if __name__ == "__main__":
    main()
