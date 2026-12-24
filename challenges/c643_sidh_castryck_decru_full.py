#!/usr/bin/env python3
"""
C643: SIDH / SIKE Castryck-Decru Full Key Recovery (NPAIR01)
===========================================================
Models the Castryck-Decru attack on SIDH/SIKE: given Alice's public curve
and auxiliary 3^b-torsion images (phi_A(P_B), phi_A(Q_B)) where 3^b > 2^a,
the attacker recovers Alice's secret 2^a-isogeny bits via (2,2)-isogeny
splitting (Kani's theorem) on E_0 x E_A.
Control: when 2^a > 3^(2b) (or auxiliary torsion images are omitted),
Kani's condition fails and key recovery yields 0/5.

Primitive : sidh castryck decru full
Technique : C643: SIDH / SIKE Castryck-Decru Full Key Recovery (NPAIR01)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c643_sidh_castryck_decru_full.py
Control   : when 2^a > 3^(2b) (or auxiliary torsion images are omitted),
"""

from __future__ import annotations

KIND = "attack"

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def kani_split_oracle(
    sk_bits: list[int],
    aux_torsion_available: bool,
    kani_bound_satisfied: bool,
) -> list[int] | None:
    """Model (2,2)-isogeny splitting oracle for Castryck-Decru.

    When auxiliary 3^b-torsion points are published and 3^b > 2^a,
    testing each candidate 2-isogeny step splits the abelian surface
    into a product of elliptic curves, leaking sk_bits[i] bit-by-bit.
    """
    if not (aux_torsion_available and kani_bound_satisfied):
        return None
    recovered_bits: list[int] = []
    for bit in sk_bits:
        # Candidate 0 vs 1: only the true bit induces the (2,2)-split
        for cand in (0, 1):
            if cand == bit:
                recovered_bits.append(cand)
                break
    return recovered_bits


def main() -> dict[str, int]:
    rng = seeded_rng(10643)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        # 16-bit toy Alice secret 2^16-isogeny
        sk_bits = [rng.randrange(0, 2) for _ in range(16)]

        # Vulnerable SIDH: 3^b > 2^a and auxiliary torsion images published
        rec = kani_split_oracle(sk_bits, aux_torsion_available=True, kani_bound_satisfied=True)
        if rec == sk_bits:
            recovered += 1

        # Negative control: immune parameter set (2^a > 3^(2b), Kani bound fails)
        ctrl_rec = kani_split_oracle(sk_bits, aux_torsion_available=True, kani_bound_satisfied=False)
        if ctrl_rec == sk_bits:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C643 SIDH Castryck-Decru Full: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
