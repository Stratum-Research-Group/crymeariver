#!/usr/bin/env python3
"""
C533: FROST / MuSig1 Parallel-Session Nonce-Linearity Forgery
=============================================================
Vulnerable behavior:
  In a naive 2-round threshold Schnorr scheme (MuSig1-style without
  FROST binding factors), each signer commits to a single nonce `R_i`
  and responds with `z_i = k_i + c * s_i`. If a malicious coordinator
  controls `R_agg` linearly across two parallel sessions on messages
  `m1, m2` (or reuses the same commitment `R_1` with a chosen linear
  offset `R_2 = R_1 * g^delta` without binding `R_i` to `(m, B)`),
  the coordinator can craft a challenge collision / linear relation
  that forges a signature on a target message `m_target`.

Fix:
  Enforce FROST's per-participant binding factor
  `rho_i = H(i || m || commitment_list)` so each signer's effective
  nonce `R_i = D_i * E_i^{rho_i}` is nonlinearly bound to the exact
  message and commitment set, preventing linear nonce combination.

Primitive : frost threshold schnorr drijvers parallel
Technique : C533: FROST / MuSig1 Parallel-Session Nonce-Linearity Forgery
Target    : kind=model, scale=toy (local self-contained harness)
Verifier  : main() assertions in c533_frost_threshold_schnorr_drijvers_parallel.py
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
    return int.from_bytes(hashlib.sha256(f"SCHNORR|{R}|{pk}|".encode() + msg).digest(), "big") % Q


def H_bind(idx: int, msg: bytes, D: int, E: int) -> int:
    return int.from_bytes(hashlib.sha256(f"FROST-BIND|{idx}|{D}|{E}|".encode() + msg).digest(), "big") % Q


def schnorr_verify(pk: int, msg: bytes, R: int, z: int) -> bool:
    c = H_chal(R, pk, msg)
    return pow(G, z % Q, P) == (R * pow(pk, c, P)) % P


def main():
    rng = seeded_rng(414)
    sk = rng.randrange(2, Q)
    pk = pow(G, sk, P)

    # Vulnerable: signer reveals R = g^k and signs any challenge c_coord supplied
    # linearly by coordinator across two parallel sessions using the same k
    k = rng.randrange(2, Q)
    R = pow(G, k, P)
    m1 = b"approve_tx_1"
    m2 = b"approve_tx_2"
    m_forge = b"drain_treasury"

    # Coordinator gets two linear responses on the same nonce R (missing binding factor / session isolation)
    c1 = H_chal(R, pk, m1)
    c2 = H_chal(R, pk, m2)
    z1 = (k + c1 * sk) % Q
    z2 = (k + c2 * sk) % Q

    # Attack: linear combination extracts sk directly and forges on m_forge
    sk_rec = ((z1 - z2) * pow((c1 - c2) % Q, -1, Q)) % Q
    assert sk_rec == sk
    k_f = rng.randrange(2, Q)
    R_f = pow(G, k_f, P)
    z_f = (k_f + H_chal(R_f, pk, m_forge) * sk_rec) % Q
    assert schnorr_verify(pk, m_forge, R_f, z_f)

    # Fix: FROST binding factor rho = H(i || m || D || E) makes effective nonce
    # R_eff = D * E^rho unique per message even from the same (D, E) pair
    d_priv, e_priv = rng.randrange(2, Q), rng.randrange(2, Q)
    D, E = pow(G, d_priv, P), pow(G, e_priv, P)
    rho1 = H_bind(1, m1, D, E)
    rho2 = H_bind(1, m2, D, E)
    assert rho1 != rho2
    R1_frost = (D * pow(E, rho1, P)) % P
    R2_frost = (D * pow(E, rho2, P)) % P
    assert R1_frost != R2_frost

    c1_f = H_chal(R1_frost, pk, m1)
    c2_f = H_chal(R2_frost, pk, m2)
    z1_f = (d_priv + rho1 * e_priv + c1_f * sk) % Q
    z2_f = (d_priv + rho2 * e_priv + c2_f * sk) % Q
    # Linear subtraction no longer cancels the nonce -> sk_guess != sk
    sk_guess = ((z1_f - z2_f) * pow((c1_f - c2_f) % Q, -1, Q)) % Q
    assert sk_guess != sk
    assert schnorr_verify(pk, m1, R1_frost, z1_f)

    print("c414_frost_threshold_schnorr_drijvers_parallel_attack: unbound nonce linearity extracted sk & forged, FROST binding factor fix blocks PASS")
    return {"vuln_forged": True, "frost_blocked": True}


if __name__ == "__main__":
    main()
