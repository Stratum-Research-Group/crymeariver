#!/usr/bin/env python3
"""
C525: Ed25519 / Schnorr Unclamped Zero/Order-Multiple Scalar Small-Subgroup Key
===============================================================================
Demonstrates why Ed25519/X25519 implementations MUST clamp private scalars and
reject small-order public keys (`pk^8 == O`):
- If an unclamped private scalar `s` is a multiple of the prime subgroup order
  `L` (`s = k * L`), then `pk = g^s = 1` (identity). Under `pk = 1`, any
  signature with `s_sig = 0, R = 1` satisfies `g^0 == 1 * 1^c` for *every*
  message (`20/20` forged).
- Control: Clamping (`s >= 2^254`) + rejecting small-order public keys
  (`pk^8 == 1`) blocks `100%` of identity-key forgeries (`0/20`).

Primitive : ed25519 unclamped identity key
Technique : C525: Ed25519 / Schnorr Unclamped Zero/Order-Multiple Scalar Small-Subgroup Key
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c525_ed25519_unclamped_identity_key.py
Control   : see negative-control assertion in main()
"""

KIND = "attack"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng
from challenges.c586_ed25519_cofactor_malleability import L, P, find_generators


def main():
    rng = seeded_rng(345)
    g, _t8 = find_generators()
    trials = 20
    forged_identity_pk = 0
    strict_pk_ctrl = 0

    for i in range(trials):
        # Unclamped scalar multiple of L -> pk = g^(k*L) == 1 (identity)
        s_bad = rng.randrange(1, 8) * L
        pk_bad = pow(g, s_bad, P)
        assert pk_bad == 1

        c = int.from_bytes(hashlib.sha256(f"any-msg-{i}".encode()).digest(), "big") % L
        # Trivial forgery (R=1, s=0) verifies under pk_bad = 1!
        if pow(g, 0, P) == (1 * pow(pk_bad, c, P)) % P:
            forged_identity_pk += 1

        # Control: reject small-order public keys (pk^8 == 1 mod P)
        if pow(pk_bad, 8, P) != 1 and pow(g, 0, P) == (1 * pow(pk_bad, c, P)) % P:
            strict_pk_ctrl += 1

    assert forged_identity_pk == trials and strict_pk_ctrl == 0
    print(f"c525_ed25519_unclamped_identity_key: forged_id_pk={forged_identity_pk}/{trials}, small_order_reject_ctrl={strict_pk_ctrl}/{trials}")


if __name__ == "__main__":
    main()
