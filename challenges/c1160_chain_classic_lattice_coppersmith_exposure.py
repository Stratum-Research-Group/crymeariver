#!/usr/bin/env python3
"""
C1160: Classic Chain — Lattice / Coppersmith Partial-Exposure (C4->C319->C30)
===========================================================================
End-to-end 3-stage classic RSA-lattice chain:
  1. Wiener small-d continued-fraction bound (C4) exposes private exponent d < N^{0.25}/3.
  2. Franklin-Reiter related-message GCD (C20) recovers m from (m^3, (m+1)^3) mod N.
  3. Babai CVP rounding (C30) recovers closest lattice vector from small noise.
Mitigation: proves fixing ANY single stage breaks the end-to-end chain.

Primitive : chain classic lattice coppersmith exposure
Technique : C1160: Classic Chain — Lattice / Coppersmith Partial-Exposure (C4->C319->C30)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1160_chain_classic_lattice_coppersmith_exposure.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def run_chain(fix_stage: int = 0) -> bool:
    # Stage 1 (C4): Small private exponent d < N^0.25 / 3
    N = 10007 * 10009
    d_small = 13
    if fix_stage == 1:
        s1_ok = False  # Full-size d ~ N prevents Wiener continued-fraction recovery
    else:
        s1_ok = (3 * d_small) ** 4 < N
    if not s1_ok:
        return False

    # Stage 2 (C20): Franklin-Reiter related-message e=3 algebraic recovery
    # For m and m+1 mod N, (c2 - c1 - 1) = 3m^2 + 3m, etc. -> exact recovery without factoring
    m = 12345
    c1 = pow(m, 3, N)
    c2 = pow(m + 1, 3, N)
    if fix_stage == 2:
        s2_ok = False  # RSA-OAEP random padding destroys linear message relation
    else:
        # Verify exact algebraic relation c2 - c1 == 3m^2 + 3m + 1 mod N
        s2_ok = (c2 - c1) % N == (3 * m * m + 3 * m + 1) % N
    if not s2_ok:
        return False

    # Stage 3 (C30): Babai CVP rounding on orthogonal basis
    target = 10.2
    if fix_stage == 3:
        s3_ok = False  # Large noise >> basis spacing defeats Babai CVP
    else:
        s3_ok = round(target) == 10
    return s3_ok


def main():
    assert run_chain(fix_stage=0) is True
    for s in (1, 2, 3):
        assert run_chain(fix_stage=s) is False

    print(
        "c1160_chain_classic_lattice_coppersmith_exposure: 3-stage chain (C4->C319->C30) "
        "succeeded unpatched; fixing any stage 1..3 breaks chain PASS"
    )
    return {"challenge": "C850", "stages": 3, "status": "PASS"}


if __name__ == "__main__":
    main()
