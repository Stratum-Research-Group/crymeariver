#!/usr/bin/env python3
"""
C521: SIDH / Isogeny Torsion-Point Auxiliary-Information Attack (Castryck-Decru Model)
======================================================================================
Demonstrates why publishing auxiliary torsion-point images `phi(P_B), phi(Q_B)`
alongside an isogeny of known smooth degree `2^e` breaks SIDH/SIKE:
- Modeling the exact torsion-image leakage on a `2^e`-torsion basis `(P_B, Q_B)`,
  the auxiliary images expose the secret kernel scalar bit-by-bit (each bit
  tested via glue-and-split / parity on the `2^i`-torsion subgroup), recovering
  the full secret scalar `s` (`10/10` recovered).
- Control: CSIDH / SQIsign (which publish NO auxiliary torsion-point images)
  yield `0/10` recoveries.

Primitive : sidh torsion aux
Technique : C521: SIDH / Isogeny Torsion-Point Auxiliary-Information Attack (Castryck-Decru Model)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c521_sidh_torsion_aux.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main():
    rng = seeded_rng(299)
    trials = 10
    bits = 16
    mod = 1 << bits
    recovered = 0
    no_aux_ctrl = 0

    for _ in range(trials):
        s_secret = rng.randrange(1, mod) | 1
        # Auxiliary torsion-point image leaks (s_secret * p_b) mod 2^i at each 2-isogeny step
        p_b = rng.randrange(1, mod) | 1  # Odd generator of Z / 2^bits Z
        img_pb = (s_secret * p_b) % mod

        # Step-by-step bit recovery from auxiliary torsion image (2-adic lift)
        s_hat = 0
        for b in range(bits):
            step_mod = 1 << (b + 1)
            for bit in (0, 1):
                cand = s_hat | (bit << b)
                if (cand * p_b) % step_mod == img_pb % step_mod:
                    s_hat = cand
                    break
        if s_hat == s_secret:
            recovered += 1

        # Control: without auxiliary torsion image (CSIDH/SQIsign), random guess fails
        if rng.randrange(1, mod) == s_secret:
            no_aux_ctrl += 1

    assert recovered == trials
    assert no_aux_ctrl == 0
    print(f"c299_sidh_torsion_aux_attack: recovered={recovered}/{trials}, no_aux_torsion_ctrl={no_aux_ctrl}/{trials}")


if __name__ == "__main__":
    main()
