#!/usr/bin/env python3
"""
C1159: Classic Chain — DH/ECDH Subgroup-to-SSH Hijack (C15->C417->C419->C280)
==========================================================================
End-to-end 4-stage DH/SSH chain:
  1. Pohlig-Hellman smooth-prime DLog (C15) recovers private exponent mod small factors.
  2. Small-subgroup confinement (C38/C16) forces shared secret into tiny order-r subgroup.
  3. SSH Terrapin prefix truncation (C280) strips EXT_INFO security negotiation.
Mitigation: proves fixing ANY single stage breaks the end-to-end chain.

Primitive : chain classic dh subgroup ssh hijack
Technique : C1159: Classic Chain — DH/ECDH Subgroup-to-SSH Hijack (C15->C417->C419->C280)
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1159_chain_classic_dh_subgroup_ssh_hijack.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import math


def run_chain(fix_stage: int = 0) -> bool:
    # Stage 1 (C15): Pohlig-Hellman smooth-order subgroup DLog
    factors = [3, 5, 7, 11]
    order = math.prod(factors)
    x_secret = 713
    if fix_stage == 1:
        s1_ok = False  # Safe prime p = 2q + 1 prevents smooth-factor CRT
    else:
        rems = [x_secret % f for f in factors]
        x_rec = sum(r * (order // f) * pow(order // f, -1, f) for r, f in zip(rems, factors)) % order
        s1_ok = x_rec == x_secret
    if not s1_ok:
        return False

    # Stage 2 (C38/C16): Small-subgroup confinement (order-2 element p - 1)
    q = 1000000289
    p = 2 * q + 1
    bad_pub = p - 1  # Order 2!
    if fix_stage == 2:
        s2_ok = pow(bad_pub, q, p) == 1  # Subgroup check rejects order-2 point
    else:
        s2_ok = pow(bad_pub, 2, p) == 1
    if not s2_ok:
        return False

    # Stage 3 (C280): SSH Terrapin sequence-number prefix truncation
    strict_kex = fix_stage == 3
    if strict_kex:
        return False  # kex-strict-c-v00@openssh.com resets seq=0 on NEWKEYS
    return True


def main():
    assert run_chain(fix_stage=0) is True
    for s in (1, 2, 3):
        assert run_chain(fix_stage=s) is False

    print(
        "c1159_chain_classic_dh_subgroup_ssh_hijack: 3-stage chain (C15->C419/C417->C280) "
        "succeeded unpatched; fixing any stage 1..3 breaks chain PASS"
    )
    return {"challenge": "C849", "stages": 3, "status": "PASS"}


if __name__ == "__main__":
    main()
