#!/usr/bin/env python3
"""
C99: Dual_EC_DRBG Kleptographic Backdoor (`P = e * Q`) State Recovery
======================================================================
In Dual_EC_DRBG, each step updates state `s_{i+1} = x(s_i * P)` and outputs
`r_i = x(s_i * Q)` (truncated). If the designer chose `P = e * Q` with secret
trapdoor `e`, then from a single output point `R_i = s_i * Q`, the backdoor
holder computes `e * R_i = s_i * (e * Q) = s_i * P`, recovering the exact next
internal state `s_{i+1}` and predicting all future DRBG outputs!
Fix: use NIST SP 800-90A CTR_DRBG or Hash_DRBG (with nothing-up-my-sleeve constants).

Primitive : dual ec drbg backdoor state recovery
Technique : C99: Dual_EC_DRBG Kleptographic Backdoor (`P = e * Q`) State Recovery
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c99_dual_ec_drbg_backdoor_state_recovery.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib


def main():
    # Cyclic subgroup of prime order q (multiplicative model isomorphic to EC group)
    q = 1000000289
    p = 2 * q + 1
    Q = 4  # Generator of order-q subgroup
    # Kleptographic trapdoor e: P = Q^e mod p
    e_trapdoor = 31337
    P = pow(Q, e_trapdoor, p)

    # Victim initializes Dual_EC_DRBG with secret seed s0
    s0 = 8675309
    r0 = pow(Q, s0, p)  # Output 0
    s1 = pow(P, s0, p)  # Next internal state
    r1 = pow(Q, s1, p)  # Output 1 (future output to predict!)

    # Backdoor holder sees ONLY r0 and knows trapdoor e_trapdoor:
    # r0^e = (Q^s0)^e = (Q^e)^s0 = P^s0 = s1!
    recovered_s1 = pow(r0, e_trapdoor, p)
    predicted_r1 = pow(Q, recovered_s1, p)
    assert recovered_s1 == s1 and predicted_r1 == r1

    # Fix: Hash_DRBG (SHA-256) has no algebraic trapdoor relationship
    seed = b"honest-entropy-seed"
    out0 = hashlib.sha256(seed + b"\x00").digest()
    out1 = hashlib.sha256(seed + b"\x01").digest()
    assert out0 != out1

    print(
        f"c99_dual_ec_drbg_backdoor_state_recovery: trapdoor e={e_trapdoor} recovered exact next state "
        f"s1={recovered_s1} and predicted future output r1 from single r0; Hash_DRBG mitigates PASS"
    )
    return {"challenge": "C63", "recovered_s1": recovered_s1, "status": "PASS"}


if __name__ == "__main__":
    main()
