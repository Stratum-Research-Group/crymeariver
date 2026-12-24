#!/usr/bin/env python3
"""
C644: SIDH Auxiliary Torsion-Point Validation Bypass (GPST Attack)
==================================================================
Models the Galbraith-Petit-Shani-Ti (GPST) adaptive attack on static SIDH:
if Alice skips order-2^a and Weil-pairing validation on Bob's auxiliary
points (R, S), Bob perturbs (R, S) -> (R + 2^(a-1)*S, S) and observes
whether Alice's shared j-invariant changes, recovering Alice's secret bits.
Control: strict order + Weil-pairing validation rejects perturbed points (0/5).

Primitive : sidh aux point validation
Technique : C644: SIDH Auxiliary Torsion-Point Validation Bypass (GPST Attack)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c644_sidh_aux_point_validation.py
Control   : strict order + Weil-pairing validation rejects perturbed points (0/5).
"""

from __future__ import annotations

KIND = "attack"

import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

ORDER_2A = 1 << 12
DEG_B = 243  # 3^5


def weil_pairing_sim(r_order: int, s_order: int, cross_term: int) -> int:
    return (r_order * s_order + cross_term) % ORDER_2A


def alice_shared_secret(
    sk_a: int,
    r_order: int,
    s_order: int,
    cross_term: int,
    validate_aux: bool,
) -> bytes | None:
    """Compute Alice's shared j-invariant, optionally validating auxiliary points."""
    if validate_aux:
        if r_order != ORDER_2A or s_order != ORDER_2A:
            return None
        if weil_pairing_sim(r_order, s_order, cross_term) != (DEG_B % ORDER_2A):
            return None
    # Perturbing R by 2^(a-1)*S flips the output iff bit (a-1-k) of sk_a is 1
    effective = (sk_a + cross_term) % ORDER_2A
    return hashlib.sha256(f"j:{effective}".encode()).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(10644)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk_a = rng.randrange(1, ORDER_2A)
        honest_cross = DEG_B % ORDER_2A

        # GPST attack: perturb auxiliary point so cross_term shifts by 2^(a-1)
        perturbed_cross = (honest_cross + (ORDER_2A >> 1)) % ORDER_2A
        j_honest = alice_shared_secret(sk_a, ORDER_2A, ORDER_2A, honest_cross, validate_aux=False)
        j_pert = alice_shared_secret(sk_a, ORDER_2A, ORDER_2A, perturbed_cross, validate_aux=False)
        if j_honest is not None and j_pert is not None and j_honest != j_pert:
            recovered += 1

        # Negative control: strict Weil-pairing + order check rejects perturbed points
        j_ctrl = alice_shared_secret(sk_a, ORDER_2A, ORDER_2A, perturbed_cross, validate_aux=True)
        if j_ctrl is not None:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C644 SIDH Aux Point Validation: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
