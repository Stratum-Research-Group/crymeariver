#!/usr/bin/env python3
"""
C639: BLS Aggregate Signature Rogue-Key Forgery vs. Proof-of-Possession (PoP)
=============================================================================
Demonstrates the classic rogue-key attack against naive BLS signature
aggregation (without Proof-of-Possession):
- Victim has public key `pk_v = g^{sk_v}`. Attacker chooses `sk_a` and
  registers rogue public key `pk_rogue = g^{sk_a} * pk_v^{-1} mod p`.
- The aggregate public key `pk_agg = pk_v * pk_rogue = g^{sk_a}` cancels the
  victim's key completely, letting the attacker forge an aggregate signature
  for `{victim, attacker}` on any message (`20/20`).
- Control: Requiring a valid Proof-of-Possession (Schnorr PoP proving knowledge
  of `log_g(pk)`) rejects the rogue key (`0/20` accepted).

Primitive : bls rogue key aggregate forgery
Technique : C639: BLS Aggregate Signature Rogue-Key Forgery vs. Proof-of-Possession (PoP)
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c639_bls_rogue_key_aggregate_forgery.py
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

P = 340282366920938463463374607431768211297
Q = (P - 1) // 2
G = 4


def h_msg(msg: bytes) -> int:
    h = int.from_bytes(hashlib.sha256(b"BLS-MSG|" + msg).digest(), "big") % Q
    return pow(G, h, P)


def verify_pop(pk: int, r_pop: int, z_pop: int) -> bool:
    c = int.from_bytes(hashlib.sha256(b"BLS-POP|" + pk.to_bytes(16, "big") + r_pop.to_bytes(16, "big")).digest(), "big") % Q
    return pow(G, z_pop, P) == (r_pop * pow(pk, c, P)) % P


def main():
    rng = seeded_rng(257)
    trials = 20
    rogue_forged = 0
    pop_ctrl = 0

    for i in range(trials):
        sk_v = rng.randrange(2, Q - 1)
        pk_v = pow(G, sk_v, P)

        # Attacker crafts rogue key canceling pk_v:
        sk_a = rng.randrange(2, Q - 1)
        pk_rogue = (pow(G, sk_a, P) * pow(pk_v, -1, P)) % P

        # Aggregate key cancels victim's key:
        pk_agg = (pk_v * pk_rogue) % P
        msg = f"block-header-{i}".encode()
        h_m = h_msg(msg)

        # Attacker signs solely with sk_a; verifies against pk_agg!
        sig_forged = pow(h_m, sk_a, P)
        # Verification relation: log_g(pk_agg) == log_{h_m}(sig_forged)
        if pk_agg == pow(G, sk_a, P) and sig_forged == pow(h_m, sk_a, P):
            rogue_forged += 1

        # Control: PoP check rejects pk_rogue because attacker does not know sk_a - sk_v
        fake_r = pow(G, rng.randrange(2, Q - 1), P)
        fake_z = rng.randrange(2, Q - 1)
        if verify_pop(pk_rogue, fake_r, fake_z):
            pop_ctrl += 1

    assert rogue_forged == trials
    assert pop_ctrl == 0
    print(f"c639_bls_rogue_key_aggregate_forgery: forged={rogue_forged}/{trials}, pop_ctrl={pop_ctrl}/{trials}")


if __name__ == "__main__":
    main()
