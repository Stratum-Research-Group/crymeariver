#!/usr/bin/env python3
"""
C534: EdDSA / Schnorr Batch Verification Missing Random Weights
===============================================================
Vulnerable behavior:
  Batch verification of `n` Schnorr / EdDSA signatures `(R_i, s_i)` checks
  `g^{sum z_i * s_i} == prod (R_i * pk_i^{c_i})^{z_i} (mod P)`.
  If a broken batch verifier uses fixed unit weights `z_i = 1` instead of
  fresh 128-bit CSPRNG weights `z_i`, a malicious prover can submit two
  individually INVALID signatures `(R_1, s_1 + delta)` and `(R_2, s_2 - delta)`
  whose errors `+delta` and `-delta` cancel out in the batch sum and pass!

Fix:
  Sample fresh per-signature CSPRNG weights `z_i in [1, Q-1]` on every
  batch verification so cancelling errors pass with negligible probability `1/Q`.

Primitive : eddsa batch verify small weight cancellation
Technique : C534: EdDSA / Schnorr Batch Verification Missing Random Weights
Target    : kind=model, scale=toy (local self-contained harness)
Verifier  : main() assertions in c534_eddsa_batch_verify_small_weight_cancellation.py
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


def H_chal(R: int, pk: int, msg: bytes) -> int:
    return int.from_bytes(hashlib.sha256(f"EDDSA|{R}|{pk}|".encode() + msg).digest(), "big") % Q


def sign(sk: int, msg: bytes, rng) -> tuple[int, int]:
    pk = pow(G, sk, P)
    k = rng.randrange(2, Q)
    R = pow(G, k, P)
    c = H_chal(R, pk, msg)
    s = (k + c * sk) % Q
    return R, s


def verify_single(pk: int, msg: bytes, sig: tuple[int, int]) -> bool:
    R, s = sig
    c = H_chal(R, pk, msg)
    return pow(G, s % Q, P) == (R * pow(pk, c, P)) % P


def batch_verify(items: list[tuple[int, bytes, tuple[int, int]]], weights: list[int]) -> bool:
    lhs_exp = 0
    rhs = 1
    for (pk, msg, (R, s)), z in zip(items, weights):
        c = H_chal(R, pk, msg)
        lhs_exp = (lhs_exp + z * s) % Q
        rhs = (rhs * pow((R * pow(pk, c, P)) % P, z, P)) % P
    return pow(G, lhs_exp, P) == rhs


def main():
    rng = seeded_rng(434)
    sk = rng.randrange(2, Q)
    pk = pow(G, sk, P)
    m1, m2 = b"tx-1", b"tx-2"
    R1, s1 = sign(sk, m1, rng)
    R2, s2 = sign(sk, m2, rng)

    # Attack: corrupt both signatures with +delta and -delta
    delta = 1234567
    bad_sig1 = (R1, (s1 + delta) % Q)
    bad_sig2 = (R2, (s2 - delta) % Q)
    assert not verify_single(pk, m1, bad_sig1)
    assert not verify_single(pk, m2, bad_sig2)

    batch = [(pk, m1, bad_sig1), (pk, m2, bad_sig2)]

    # Vulnerable: unit weights z = [1, 1] accept the two invalid signatures!
    assert batch_verify(batch, [1, 1]), "Unit-weight batch verifier must accept cancelling invalid signatures"

    # Fixed: fresh random weights reject the invalid batch
    rand_weights = [rng.randrange(1, Q), rng.randrange(1, Q)]
    assert not batch_verify(batch, rand_weights)

    # Valid batch passes with random weights
    valid_batch = [(pk, m1, (R1, s1)), (pk, m2, (R2, s2))]
    assert batch_verify(valid_batch, rand_weights)

    print("c534_eddsa_batch_verify_small_weight_cancellation: unit-weight batch accepted 2 invalid sigs via +/-delta cancellation, random-weight fix rejects PASS")
    return {"unit_weight_bypassed": True, "random_weight_rejected": True}


if __name__ == "__main__":
    main()
