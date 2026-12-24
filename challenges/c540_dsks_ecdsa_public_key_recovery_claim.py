#!/usr/bin/env python3
"""
C540: Duplicate-Signature Key Selection (DSKS) — Stealing Ownership of an ECDSA Signature
=========================================================================================
Vulnerable behavior:
  In standard ECDSA, the message digest `z = H(m)` does NOT include the
  signer's public key `Q`. Given Alice's valid signature `(r, s)` on `m`
  (with `R = k*G` and `s = k^{-1}*(z + r*d_alice)`), an attacker Bob can
  pick ANY arbitrary nonce `k_bob` (or use `R` directly) and compute a
  brand-new valid public key `Q_bob = r^{-1} * (s*R_bob - z*G)` under
  which Alice's EXACT signature `(r, s)` verifies as if Bob signed `m`!

Fix:
  Bind the signer's public key into the signed digest (`z = H(pk || m)`,
  Ed25519 / Exclusive-Ownership style) so a signature can only verify
  under the exact public key that produced it.

Primitive : dsks ecdsa public key recovery claim
Technique : C540: Duplicate-Signature Key Selection (DSKS) — Stealing Ownership of an ECDSA Signature
Target    : kind=model, scale=toy (local self-contained harness)
Verifier  : main() assertions in c540_dsks_ecdsa_public_key_recovery_claim.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
SCALE = "toy"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4


def H_msg(msg: bytes) -> int:
    return int.from_bytes(hashlib.sha256(msg).digest(), "big") % Q


def H_bound(pk: int, msg: bytes) -> int:
    return int.from_bytes(hashlib.sha256(f"{pk}|".encode() + msg).digest(), "big") % Q


def verify_vuln(pk: int, msg: bytes, R: int, r: int, s: int) -> bool:
    z = H_msg(msg)
    w = pow(s, -1, Q)
    u1, u2 = (z * w) % Q, (r * w) % Q
    return (pow(G, u1, P) * pow(pk, u2, P)) % P == R


def verify_fixed(pk: int, msg: bytes, R: int, r: int, s: int) -> bool:
    z = H_bound(pk, msg)
    w = pow(s, -1, Q)
    u1, u2 = (z * w) % Q, (r * w) % Q
    return (pow(G, u1, P) * pow(pk, u2, P)) % P == R


def main():
    rng = seeded_rng(486)
    msg = b"I am the rightful owner of Patent #998877"
    d_alice = rng.randrange(2, Q)
    pk_alice = pow(G, d_alice, P)

    # Alice signs msg
    k = rng.randrange(2, Q)
    R = pow(G, k, P)
    r = R % Q
    z = H_msg(msg)
    s = (pow(k, -1, Q) * (z + r * d_alice)) % Q
    assert verify_vuln(pk_alice, msg, R, r, s)

    # Attack (DSKS): Bob picks a DIFFERENT R_bob = g^{k_bob} with same r? Or shifts R:
    # Even simpler: for ANY chosen scalar a, set R_bob = R^a, and compute
    # pk_bob = (R_bob^s * G^{-z})^{r^{-1}} mod P -> Alice's EXACT (r, s) verifies under pk_bob != pk_alice!
    k_bob = rng.randrange(2, Q)
    R_bob = pow(G, k_bob, P)
    pk_bob = pow((pow(R_bob, s, P) * pow(G, (-z) % Q, P)) % P, pow(r, -1, Q), P)
    assert pk_bob != pk_alice
    assert verify_vuln(pk_bob, msg, R_bob, r, s), "DSKS must make Alice's exact (r, s) verify under Bob's pk_bob"

    # Fix: public-key-bound digest H(pk || m) rejects DSKS key substitution
    z_alice_f = H_bound(pk_alice, msg)
    s_alice_f = (pow(k, -1, Q) * (z_alice_f + r * d_alice)) % Q
    assert verify_fixed(pk_alice, msg, R, r, s_alice_f)
    assert not verify_fixed(pk_bob, msg, R_bob, r, s_alice_f)

    print("c540_dsks_ecdsa_public_key_recovery_claim: DSKS crafted pk_bob != pk_alice verifying Alice's exact (r, s), H(pk||m) fix rejects PASS")
    return {"dsks_succeeded": True, "bound_rejected": True}


if __name__ == "__main__":
    main()
