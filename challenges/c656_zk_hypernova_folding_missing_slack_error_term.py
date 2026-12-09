#!/usr/bin/env python3
"""
C656: HyperNova / Nova Folding Missing Cross-Term Commitment (`T`) Soundness Bug
================================================================================
In Nova/HyperNova relaxed R1CS folding, combining two instances (u1, E1) and
(u2, E2) with verifier challenge `r` requires committing to the cross-term `T`
before `r` is chosen and updating `E' = E1 + r*T + r^2*E2`. If the verifier
omits the cross-term `T` check, a prover can fold an unsatisfiable instance
(nonzero residual) by picking a forged `E'` after seeing `r`!
Fix: absorb `Commit(T)` into Fiat-Shamir before deriving `r`, and check
`Commit(E') == Commit(E1) + r*Commit(T) + r^2*Commit(E2)`.
"""

KIND = "model"


def main():
    p = 10007
    # Relaxed R1CS scalar analog: A*B == u*C + E mod p
    # Instance 1 (valid): 3*4 == 1*12 + 0
    a1, b1, c1, u1, e1 = 3, 4, 12, 1, 0
    # Instance 2 (invalid witness!): 5*6 = 30 != 1*29 + 0 (off by +1)
    a2, b2, c2, u2, e2 = 5, 6, 29, 1, 0
    assert (a1 * b1 - u1 * c1 - e1) % p == 0
    assert (a2 * b2 - u2 * c2 - e2) % p != 0

    r = 7
    a_f = (a1 + r * a2) % p
    b_f = (b1 + r * b2) % p
    c_f = (c1 + r * c2) % p
    u_f = (u1 + r * u2) % p

    # True cross-term T = (a1*b2 + a2*b1 - u1*c2 - u2*c1) mod p
    T_true = (a1 * b2 + a2 * b1 - u1 * c2 - u2 * c1) % p
    e_expected = (e1 + r * T_true + r * r * e2) % p

    # Vulnerable verifier lets prover supply arbitrary e_forged after seeing r:
    e_forged = (a_f * b_f - u_f * c_f) % p
    assert (a_f * b_f - u_f * c_f - e_forged) % p == 0  # Unsatisfiable instance accepted!

    # Fixed verifier checks e_forged == e_expected (rejects because e2 was actually 1, not 0!)
    assert e_forged != e_expected

    print(
        f"c656_zk_hypernova_folding_missing_slack_error_term: forged E'={e_forged} hid invalid "
        f"folded witness; strict E'==E1+r*T+r^2*E2 ({e_expected}) rejects PASS"
    )
    return {"challenge": "C656", "e_forged": e_forged, "e_expected": e_expected, "status": "PASS"}


if __name__ == "__main__":
    main()
