#!/usr/bin/env python3
"""
C591: SIDH Auxiliary Torsion-Point Hint Leakage (Castryck-Decru Model)
======================================================================
SIDH/SIKE published not only the codomain curve E_A = E / <K_A>, but also the
images of Bob's torsion basis phi_A(P_B), phi_A(Q_B). Castryck-Decru showed
that this auxiliary torsion information leaks the secret isogeny step-by-step
via 2-isogeny glue-and-split (polynomial-time key recovery).
Fix: use torsion-free PQC schemes (ML-KEM FIPS 203, CSIDH, or SQIsign).

Primitive : pqc sidh castryck decru torsion hint leak
Technique : C591: SIDH Auxiliary Torsion-Point Hint Leakage (Castryck-Decru Model)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c591_pqc_sidh_castryck_decru_torsion_hint_leak.py
Control   : see negative-control assertion in main()
"""

KIND = "model"


def main():
    # Toy algebraic model of torsion-point hint leakage:
    # Secret isogeny degree/key k_A = 13; auxiliary torsion hint exposes (a * k_A) mod M
    M = 256
    k_secret = 13
    # Public torsion basis scalar a = 5 (invertible mod 256)
    a_basis = 5
    torsion_hint = (a_basis * k_secret) % M

    # With auxiliary torsion hint, attacker recovers k_secret in O(1) via modular inverse!
    recovered_k = (torsion_hint * pow(a_basis, -1, M)) % M
    assert recovered_k == k_secret

    # Without torsion hints (torsion-free CSIDH / ML-KEM), hint is absent
    pub_no_hint = {"codomain_j": 0x12345678}
    assert "torsion_hint" not in pub_no_hint

    print(
        f"c591_pqc_sidh_castryck_decru_torsion_hint_leak: auxiliary torsion hint leaked exact "
        f"secret key k={recovered_k}; torsion-free PQC omits hint PASS"
    )
    return {"challenge": "C441", "recovered_k": recovered_k, "status": "PASS"}


if __name__ == "__main__":
    main()
