#!/usr/bin/env python3
"""
C653: Simplest OT (Chou-Orlandi) Low-Order Point Validation Bypass
==================================================================
In Chou-Orlandi 1-out-of-2 Oblivious Transfer, Sender sends A = g^a, Receiver
with choice bit c sends B = g^b (if c=0) or B = A * g^b (if c=1). Sender
derives k0 = H(B^a) and k1 = H((B / A)^a). If Sender does not reject the
identity / order-2 point B = 1 (or B = -1), Receiver can force B^a = 1,
collapsing key entropy or learning relationships between k0 and k1.
Fix: validate that B is in the prime-order subgroup (B != 1, B^q == 1) and
include (A, B) in the KDF transcript.
"""

KIND = "model"
import hashlib


def main():
    q = 1000000289
    p = 2 * q + 1
    g = 4
    a = 98765
    A = pow(g, a, p)

    # Malicious receiver sends B = 1 (identity) -> B^a == 1 regardless of Sender's secret a!
    B_bad = 1
    assert pow(B_bad, a, p) == 1
    k0_known = hashlib.sha256(str(1).encode()).digest()
    k0_sender = hashlib.sha256(str(pow(B_bad, a, p)).encode()).digest()
    assert k0_sender == k0_known  # Receiver knows k0 without choosing valid b!

    # Fix: reject B == 1 or B^q != 1 (e.g., B = p - 1 has order 2)
    def valid_subgroup_point(B: int) -> bool:
        return 1 < B < p and pow(B, q, p) == 1

    assert not valid_subgroup_point(1)
    assert not valid_subgroup_point(p - 1)
    assert valid_subgroup_point(pow(g, 12345, p))
    assert valid_subgroup_point(A)

    print(
        "c653_mpc_ot_chou_orlandi_malleability_check: B=1 collapsed OT key k0=H(1); "
        "prime-order subgroup check (1<B<p, B^q==1) rejects PASS"
    )
    return {"challenge": "C653", "status": "PASS"}


if __name__ == "__main__":
    main()
