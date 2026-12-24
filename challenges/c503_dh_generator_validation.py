#!/usr/bin/env python3
"""
C503: Diffie-Hellman Malicious Peer Public Key (pub=1 / pub=p-1) Collapse
========================================================================
Demonstrates why Diffie-Hellman peers must validate received public keys:
- If an attacker sends `pub = 1`, the shared secret is always `1` regardless of
  the victim's private exponent `a`.
- If an attacker sends `pub = p - 1`, the shared secret is confined to `{1, p-1}`
  (order-2 subgroup), leaking `a mod 2` and collapsing entropy to 1 bit.
- Control: Strict validation `2 <= pub <= p - 2` (and safe-prime subgroup check
  `pow(pub, (p - 1) // 2, p) == 1`) rejects both malicious keys.

Primitive : dh generator validation
Technique : C503: Diffie-Hellman Malicious Peer Public Key (pub=1 / pub=p-1) Collapse
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c503_dh_generator_validation.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import secrets

# 256-bit safe prime p = 2q + 1 (for fast, self-contained demonstration)
P = int(
    "FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD1"
    "29024E088A67CC74020BBEA63B139B22514A08798E3404DD"
    "EF9519B3CD3A431B302B0A6DF25F14374FE1356D6D51C245"
    "E485B576625E7EC6F44C42E9A63A3620FFFFFFFFFFFFFFFF",
    16,
)
Q = (P - 1) // 2


def validate_dh_pub(pub: int, p: int) -> bool:
    return 2 <= pub <= p - 2 and pow(pub, (p - 1) // 2, p) == 1


def main():
    a = secrets.randbelow(Q - 2) + 2

    # Attack 1: pub = 1 collapses shared secret to 1
    s_one = pow(1, a, P)
    # Attack 2: pub = p - 1 collapses shared secret to {1, p - 1}
    s_pm1 = pow(P - 1, a, P)
    collapsed = (s_one == 1) and (s_pm1 in (1, P - 1))

    # Control: strict validation rejects 0, 1, p-1, p and accepts valid g^b
    bad_pubs = [0, 1, P - 1, P]
    rejected_bad = sum(1 for pub in bad_pubs if not validate_dh_pub(pub, P))
    good_b = secrets.randbelow(Q - 2) + 2
    good_pub = pow(4, good_b, P)  # 4 = 2^2 is a quadratic residue -> order Q
    accepted_good = validate_dh_pub(good_pub, P)

    print(
        f"c503_dh_generator_validation: collapse={int(collapsed)}/1 "
        f"(s1={s_one}, spm1_in_order2={s_pm1 in (1, P - 1)}), "
        f"bad_rejected={rejected_bad}/{len(bad_pubs)}, good_accepted={int(accepted_good)}/1"
    )
    assert collapsed is True
    assert rejected_bad == len(bad_pubs)
    assert accepted_good is True


if __name__ == "__main__":
    main()
