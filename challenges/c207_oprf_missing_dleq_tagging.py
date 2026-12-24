#!/usr/bin/env python3
"""
C207: OPRF / PrivacyPass Missing DLEQ Proof Key-Mismatch Tagging Attack
=======================================================================
Demonstrates why RFC 9497 Verifiable OPRF (VOPRF) requires a Chaum-Pedersen
DLEQ proof:
- Without a DLEQ proof that `Z = M^k` used the server's committed public key
  `pk = g^k`, a malicious server evaluates `Z_evil = M^{k_evil}` with a
  per-user secret key `k_evil != k` to tag and track a specific client's
  unblinded token (`20/20` tagged).
- Control: Enforcing the Chaum-Pedersen DLEQ proof (`log_g(pk) == log_M(Z)`)
  rejects `100%` of mismatched-key evaluations (`0/20`).

Primitive : oprf missing dleq tagging
Technique : C207: OPRF / PrivacyPass Missing DLEQ Proof Key-Mismatch Tagging Attack
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c207_oprf_missing_dleq_tagging.py
Control   : see negative-control assertion in main()
"""

KIND = "model"
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 4611686018427385619
P = 9223372036854771239
G = 4


def verify_dleq(pk: int, m_pt: int, z_pt: int, a_pt: int, b_pt: int, s_val: int) -> bool:
    c = int.from_bytes(
        hashlib.sha256(
            b"VOPRF-DLEQ|"
            + pk.to_bytes(8, "big")
            + m_pt.to_bytes(8, "big")
            + z_pt.to_bytes(8, "big")
            + a_pt.to_bytes(8, "big")
            + b_pt.to_bytes(8, "big")
        ).digest(),
        "big",
    ) % Q
    return (
        pow(G, s_val, P) == (a_pt * pow(pk, c, P)) % P
        and pow(m_pt, s_val, P) == (b_pt * pow(z_pt, c, P)) % P
    )


def main():
    rng = seeded_rng(293)
    trials = 20
    tagged_no_dleq = 0
    tagged_with_dleq = 0

    for _ in range(trials):
        k_pub = rng.randrange(2, Q - 1)
        pk = pow(G, k_pub, P)
        k_evil = rng.randrange(2, Q - 1)
        while k_evil == k_pub:
            k_evil = rng.randrange(2, Q - 1)

        m_pt = pow(G, rng.randrange(2, Q - 1), P)
        # Malicious server evaluates with per-user key k_evil != k_pub
        z_evil = pow(m_pt, k_evil, P)
        if z_evil != pow(m_pt, k_pub, P):
            tagged_no_dleq += 1  # Client without DLEQ accepts silently!

        # Control: server tries to forge DLEQ proof for z_evil under pk = g^{k_pub}
        r = rng.randrange(2, Q - 1)
        a_pt = pow(G, r, P)
        b_pt = pow(m_pt, r, P)
        c = int.from_bytes(
            hashlib.sha256(
                b"VOPRF-DLEQ|"
                + pk.to_bytes(8, "big")
                + m_pt.to_bytes(8, "big")
                + z_evil.to_bytes(8, "big")
                + a_pt.to_bytes(8, "big")
                + b_pt.to_bytes(8, "big")
            ).digest(),
            "big",
        ) % Q
        s_fake = (r + c * k_evil) % Q
        if verify_dleq(pk, m_pt, z_evil, a_pt, b_pt, s_fake):
            tagged_with_dleq += 1

    assert tagged_no_dleq == trials
    assert tagged_with_dleq == 0
    print(f"c207_oprf_missing_dleq_tagging: tagged_no_dleq={tagged_no_dleq}/{trials}, dleq_ctrl={tagged_with_dleq}/{trials}")


if __name__ == "__main__":
    main()
